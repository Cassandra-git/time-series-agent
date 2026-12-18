
"""Run from project root:
uv run python -m tests.benchmark.run_benchmark --split development
"""

import argparse
import json
import math
from collections import Counter
from pathlib import Path
from statistics import mean
from time import perf_counter

from src.services.rag import (
    get_vector_store,
    build_bm25_index,
    lexical_search,
    hybrid_search,
    enrich_query
)

ROOT = Path(__file__).resolve().parent

METHODS = ("vector", "lexical", "hybrid")

METRICS = (
    "recall@1",
    "recall@3",
    "recall@5",
    "recall@10",
    "recall@15",
    "recall@20",
    "recall@30",
    "recall_final",
    "precision@5",
    "hit@5",
    "mrr@5",
    "ndcg@5",
    "documents",
    "latency_ms",
)


def evaluate(documents, expected):

    if not expected:
        raise ValueError("Expected chunk IDs cannot be empty.")

    ids = [doc.id for doc in documents]

    if None in ids or len(ids) != len(set(ids)):
        raise ValueError("Missing or duplicate chunk IDs")

    hits = [int(i in expected) for i in ids[:5]]

    dcg = sum(
        hit / math.log2(rank + 2)
        for rank, hit in enumerate(hits)
    )

    ideal = sum(
        1 / math.log2(rank + 2)
        for rank in range(min(5, len(expected)))
    )

    return {
        **{
            f"recall@{k}": (
                len(set(ids[:k]) & expected) / len(expected)
            )
            for k in (1, 3, 5, 10, 15, 20, 30)
        },
        "recall_final": len(set(ids) & expected) / len(expected),
        "precision@5": sum(hits) / 5,
        "hit@5": float(any(hits)),
        "mrr@5": next(
            (
                1 / (i + 1)
                for i, hit in enumerate(hits)
                if hit
            ),
            0.0,
        ),
        "ndcg@5": dcg / ideal,
        "documents": len(ids),
        "retrieved_chunk_ids": ids,
        "missing_at_5": sorted(expected - set(ids[:5])),
    }


def summarize_results(results):

    if not results:
        return {}

    return {
        name: {
            metric: mean(
                row["methods"][name][metric]
                for row in results
            )
            for metric in METRICS
        }
        for name in METHODS
    }


def compute_hybrid_impact(results):

    return {
        "gain": sum(
            row["hybrid_delta"] > 0
            for row in results
        ),
        "loss": sum(
            row["hybrid_delta"] < 0
            for row in results
        ),
        "unchanged": sum(
            row["hybrid_delta"] == 0
            for row in results
        ),
    }


def print_summary(title, results, summary):

    print("\n" + "=" * 80)
    print(title)
    print(f"Number of questions: {len(results)}")
    print("=" * 80)

    if not results:
        print("No evaluable questions.")
        return

    for name, metrics in summary.items():

        print(f"\n{name.upper()}")

        for metric, value in metrics.items():
            print(f"  {metric:18}: {value:.4f}")


def test_hybrid_benchmark(
    split="all",
    query_enrichment=False,
):

    # ---------------------------------------------------------
    # 1. Load benchmark questions and reference corpus
    # ---------------------------------------------------------

    questions = json.loads(
        (ROOT / "benchmark_questions.json")
        .read_text(encoding="utf-8")
    )

    corpus = json.loads(
        (ROOT / "indexed_chunks.json")
        .read_text(encoding="utf-8")
    )

    # ---------------------------------------------------------
    # 2. Initialize retrieval methods
    # ---------------------------------------------------------

    bm25, data = build_bm25_index()
    store = get_vector_store()

    # ---------------------------------------------------------
    # 3. Verify corpus consistency
    # ---------------------------------------------------------

    current = dict(
        zip(data["ids"], data["documents"], strict=True)
    )

    reference = {
        doc["chunk_id"]: doc["content"]
        for doc in corpus
    }

    if current != reference:
        raise ValueError(
            "Indexed corpus differs from annotated snapshot; "
            "review annotations before benchmarking."
        )

    print(f"Indexed chunks: {len(current)}")

    # ---------------------------------------------------------
    # 4. Select benchmark split
    # ---------------------------------------------------------
    
    questions = [
        q for q in questions
        if split == "all" or q["split"] == split
    ]

    if not questions:
        raise ValueError(f"No questions found for split: {split}")

    coverage_counts = Counter(
        q["coverage_status"]
        for q in questions
    )

    valid_statuses = {
        "supported",
        "partial",
        "unsupported",
    }

    unknown_statuses = set(coverage_counts) - valid_statuses

    if unknown_statuses:
        raise ValueError(
            f"Unknown coverage statuses: {unknown_statuses}"
        )

    print(f"Selected split: {split}")
    print(f"Number of questions: {len(questions)}")
    print(f"Coverage distribution: {dict(coverage_counts)}")

    results = []
    skipped_questions = []

    # ---------------------------------------------------------
    # 5. Evaluate retrieval methods
    # ---------------------------------------------------------

    for q in questions:

        expected = set(q["expected_chunk_ids"])
        coverage_status = q["coverage_status"]

        # Verify that all annotated chunk IDs exist.

        missing_ids = expected - current.keys()

        if missing_ids:
            raise ValueError(
                f"Question {q['id']} references unknown chunks: "
                f"{sorted(missing_ids)}"
            )

        # Unsupported questions cannot have a meaningful recall.

        if coverage_status == "unsupported":

            skipped_questions.append({
                **q,
                "reason": "Insufficient documentary coverage",
            })

            print(
                f"\n{q['id']} SKIPPED: "
                "unsupported question"
            )

            continue

        # Supported and partial questions must have annotations.

        if not expected:
            raise ValueError(
                f"Question {q['id']} has coverage status "
                f"'{coverage_status}' but no expected chunks."
            )

        # Theoretical maximum recall with five retrieved chunks.

        max_recall_at_5 = min(5, len(expected)) / len(expected)

        # Original question: no query enrichment for the baseline.

        original_question = q["question"]

        question = (
            enrich_query(original_question)
            if query_enrichment
            else original_question
        )

        methods = {
            "vector": lambda: store.similarity_search(
                question,
                k=30,
            ),

            "lexical": lambda: [
                doc
                for doc, _, _ in lexical_search(
                    question,
                    30,
                    bm25,
                    data,
                )
            ],

            "hybrid": lambda: hybrid_search(
                question,
                bm25,
                data,
            ),
        }

        row = {
            "id": q["id"],
            "question": original_question,
            "retrieval_query": question,
            "category": q["category"],
            "difficulty": q["difficulty"],
            "coverage_status": coverage_status,
            "split": q["split"],
            "expected_knowledge": q["expected_knowledge"],
            "expected_chunk_ids": sorted(expected),
            "expected_chunk_count": len(expected),
            "max_recall_at_5": max_recall_at_5,
            "methods": {},
        }

        for name, retrieve in methods.items():

            start = perf_counter()

            docs = retrieve()

            elapsed = (
                perf_counter() - start
            ) * 1000

            row["methods"][name] = evaluate(
                docs,
                expected,
            )

            row["methods"][name]["latency_ms"] = elapsed

        vector_ids = row["methods"]["vector"]["retrieved_chunk_ids"]
        lexical_ids = row["methods"]["lexical"]["retrieved_chunk_ids"]

        row["union"] = {}

        for k in (5, 10, 15, 20, 30):
            candidate_ids = set(vector_ids[:k]) | set(lexical_ids[:k])
            row["union"][f"recall@{k}+{k}"] = len(candidate_ids & expected) /len(expected)

    

        row["hybrid_delta"] = (
            row["methods"]["hybrid"]["recall@5"]
            - row["methods"]["vector"]["recall@5"]
        )

        results.append(row)

        # Display individual results.

        print("\n" + "-" * 80)
        print(f"{q['id']} — {question}")
        print(f"Coverage: {coverage_status}")
        print(f"Difficulty: {q['difficulty']}")
        print(f"Expected chunks: {len(expected)}")
        print(f"Maximum Recall@5: {max_recall_at_5:.1%}")

        for name, metrics in row["methods"].items():

            print(
                f"  {name:8} "
                f"Recall@5={metrics['recall@5']:.1%} "
                f"Precision@5={metrics['precision@5']:.1%} "
                f"docs={metrics['documents']} "
                f"latency={metrics['latency_ms']:.2f} ms"
            )

    # ---------------------------------------------------------
    # 6. Separate results by documentary coverage
    # ---------------------------------------------------------

    supported_results = [
        row for row in results
        if row["coverage_status"] == "supported"
    ]

    partial_results = [
        row for row in results
        if row["coverage_status"] == "partial"
    ]

    # ---------------------------------------------------------
    # 7. Compute global and coverage-specific summaries
    # ---------------------------------------------------------

    summaries = {
        "supported": summarize_results(supported_results),
        "partial": summarize_results(partial_results),
        "all_evaluable": summarize_results(results),
    }

        
    union_summaries = {
        "supported": summarize_union(supported_results),
        "partial": summarize_union(partial_results),
        "all_evaluable": summarize_union(results),
    }



    print_summary(
        "UNION — SUPPORTED QUESTIONS",
        supported_results,
        {"union": union_summaries["supported"]},
    )

    print_summary(
        "UNION — PARTIALLY SUPPORTED QUESTIONS",
        supported_results,
        {"union": union_summaries["supported"]},
    )

    print_summary(
        "UNION — ALL EVALUABLE QUESTIONS",
        supported_results,
        {"union": union_summaries["supported"]},
    )

    print_summary(
        "SUPPORTED QUESTIONS — PRIMARY BENCHMARK",
        supported_results,
        summaries["supported"],
    )

    print_summary(
        "PARTIALLY SUPPORTED QUESTIONS",
        partial_results,
        summaries["partial"],
    )

    print_summary(
        "ALL EVALUABLE QUESTIONS",
        results,
        summaries["all_evaluable"],
    )

    # ---------------------------------------------------------
    # 8. Compute summaries by category and difficulty
    #    Only fully supported questions are included.
    # ---------------------------------------------------------

    categories = sorted({
        row["category"]
        for row in supported_results
    })

    difficulties = sorted({
        row["difficulty"]
        for row in supported_results
    })

    by_category = {}

    for category in categories:

        subset = [
            row for row in supported_results
            if row["category"] == category
        ]

        by_category[category] = {
            "question_count": len(subset),
            "metrics": summarize_results(subset),
        }

    by_difficulty = {}

    for difficulty in difficulties:

        subset = [
            row for row in supported_results
            if row["difficulty"] == difficulty
        ]

        by_difficulty[difficulty] = {
            "question_count": len(subset),
            "metrics": summarize_results(subset),
        }

    # ---------------------------------------------------------
    # 9. Analyze hybrid retrieval impact
    # ---------------------------------------------------------

    impact = {
        "supported": compute_hybrid_impact(supported_results),
        "partial": compute_hybrid_impact(partial_results),
        "all_evaluable": compute_hybrid_impact(results),
    }

    # ---------------------------------------------------------
    # 10. Compute documentary coverage
    # ---------------------------------------------------------

    coverage = {
        "total_questions": len(questions),
        "supported": coverage_counts.get("supported", 0),
        "partial": coverage_counts.get("partial", 0),
        "unsupported": coverage_counts.get("unsupported", 0),
        "evaluated_questions": len(results),
        "skipped_questions": len(skipped_questions),
        "full_coverage_rate": (
            coverage_counts.get("supported", 0)
            / len(questions)
        ),
    }

    # ---------------------------------------------------------
    # 11. Compute theoretical Recall@5 ceiling
    # ---------------------------------------------------------

    recall_ceiling = {
        "supported": (
            mean(
                row["max_recall_at_5"]
                for row in supported_results
            )
            if supported_results else None
        ),
        "partial": (
            mean(
                row["max_recall_at_5"]
                for row in partial_results
            )
            if partial_results else None
        ),
        "all_evaluable": (
            mean(
                row["max_recall_at_5"]
                for row in results
            )
            if results else None
        ),
    }

    # ---------------------------------------------------------
    # 12. Display final results
    # ---------------------------------------------------------

    print("\n" + "=" * 80)
    print("FINAL BENCHMARK RESULTS")
    print("=" * 80)

    print("\nDocumentary coverage:")

    for key, value in coverage.items():
        print(f"  {key}: {value}")

    print("\nTheoretical Recall@5 ceiling:")

    for key, value in recall_ceiling.items():
        if value is not None:
            print(f"  {key}: {value:.2%}")

    print("\nHybrid impact on supported questions:")
    print(impact["supported"])

    print("\nPrimary Recall@5 results:")

    for name, metrics in summaries["supported"].items():
        print(f"  {name:8}: {metrics['recall@5']:.2%}")

    # ---------------------------------------------------------
    # 13. Export benchmark results
    # ---------------------------------------------------------
    experiment = (
        "candidate_depth_enriched"
        if query_enrichment
        else "candidate_depth"
    )
    output = {
        "experiment": experiment,
        "query_enrichment": query_enrichment,
        "union_summary": union_summaries,
        "split": split,
        "indexed_chunks": len(current),
        "coverage": coverage,
        "recall_ceiling": recall_ceiling,
        "summary": summaries,
        "by_category": by_category,
        "by_difficulty": by_difficulty,
        "impact": impact,
        "questions": results,
        "skipped_questions": skipped_questions,
    }

    output_path = (
        ROOT / f"benchmark_results_{experiment}_recall30_{split}.json"
    )

    output_path.write_text(
        json.dumps(
            output,
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    print(f"\nResults exported to: {output_path.resolve()}")

    return summaries


def summarize_union(results):
    if not results:
        return {}

    return {
            metric: mean(
                row["union"][metric]
                for row in results
            )
            for metric in results[0]["union"]
    }

def reciprocal_rank_fusion(vectors_ids:list[str],
                           lexical_ids:list[str],
                           c:int) -> list[str]:
    
    scores = { }
    for i in range(len(vectors_ids)):
        scores[vectors_ids[i]] = (1/(c + i + 1) ) + scores.get(vectors_ids[i], 0)
   
    for j in range(len(lexical_ids)):
        scores[lexical_ids[j]] = ( 1/ (c + j +1) ) + scores.get(lexical_ids[j], 0)

    return (sorted(scores, key=scores.get, reverse=True))

   

import json
import math
from statistics import mean


def test_rrf_benchmark(c:int=10):

    results = {}

    with open(
        "tests/benchmark/benchmark_results_candidate_depth_recall30_development.json",
        "r"
    ) as f:

        data = json.load(f)

        for row in data["questions"]:

            vector_ids = row["methods"]["vector"]["retrieved_chunk_ids"]
            lexical_ids = row["methods"]["lexical"]["retrieved_chunk_ids"]
            expected = set(row["expected_chunk_ids"])
            
            chunks = reciprocal_rank_fusion(
                vectors_ids=vector_ids,
                lexical_ids=lexical_ids,
                c=c,
            )

            # Identification des chunks pertinents
            hits = [int(chunk_id in expected) for chunk_id in chunks[:5]]

            # MRR@5
            mrr = next(
                (1 / (i + 1) for i, hit in enumerate(hits) if hit),
                0.0
            )

            # DCG@5
            dcg = sum(
                hit / math.log2(i + 2)
                for i, hit in enumerate(hits)
            )

            # IDCG@5 : classement idéal
            idcg = sum(
                1 / math.log2(i + 2)
                for i in range(min(5, len(expected)))
            )

            results[row["id"]] = {
                "coverage_status": row["coverage_status"],
                "recall@5": sum(hits) / len(expected),
                "hit@5": int(any(hits)),
                "precision@5": sum(hits) / 5,
                "mrr@5": mrr,
                "ndcg@5": dcg / idcg if idcg else 0.0,
                "retrieved_chunk_ids": chunks[:5],
                "expected_chunk_ids": sorted(expected)
            }

    # Agrégation des métriques
    metrics = (
        "recall@5",
        "hit@5",
        "precision@5",
        "mrr@5",
        "ndcg@5"
    )

    supported_results = [
        row for row in results.values()
        if row["coverage_status"] == "supported"
    ]

    partial_results = [
        row for row in results.values()
        if row["coverage_status"] == "partial"
    ]

    groups = {
        "supported": supported_results,
        "partial": partial_results,
        "all_evaluable": list(results.values())
    }

    summary = {
        group: {
            metric: mean(row[metric] for row in rows)
            for metric in metrics
        } if rows else {}
        for group, rows in groups.items()
    }

    # Affichage des résultats
    for group, values in summary.items():
        print(f"\n--- {group.upper()} ---")

        for metric, value in values.items():
            print(f"{metric}: {value:.2%}")

    # Export des résultats
    output = {
        "experiment": "rrf",
        "split": data["split"],
        "c": 60,
        "summary": summary,
        "questions": results
    }

    with open(
        "tests/benchmark/benchmark_results_rrf_development.json",
        "w"
    ) as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    return output


if __name__ == "__main__":

    test_rrf_benchmark()
            
   







# if __name__ == "__main__":

#     parser = argparse.ArgumentParser()

#     parser.add_argument(
#         "--split",
#         choices=["all", "development", "validation"],
#         default="development",
#     )

#     args = parser.parse_args()

#     test_hybrid_benchmark(args.split)



# if __name__ == "__main__":

#     parser = argparse.ArgumentParser()

#     parser.add_argument(
#         "--split",
#         choices=["all", "development", "validation"],
#         default="development",
#     )

#     parser.add_argument(
#         "--enrich",
#         action="store_true",
#     )

#     args = parser.parse_args()

#     test_hybrid_benchmark(
#         split=args.split,
#         query_enrichment=args.enrich,
#     )