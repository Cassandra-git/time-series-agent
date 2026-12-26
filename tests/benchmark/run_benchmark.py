
"""Run from project root:
uv run python -m tests.benchmark.run_benchmark --split development
"""


# Plan des expérimentations (ordre historique)
# E1   : comparaison vectorielle, BM25 et hybride sans enrichissement.
# E2   : même benchmark avec enrichissement des requêtes.
# E3.1 : profondeur de récupération et rappel de l’union.
# E3.2–E3.3 : RRF et variation de c (même fonction de benchmark).
# E3.4 : cross-encoder sur l’union des candidats.
# E3.5 : cache des scores et comparaison des profondeurs.
# E3.6 : pondération RRF par alpha.
# E3.7 : grille c / alpha et plafond oracle.
# E3.8 : analyse de l’union et des profondeurs finales ; pas de fonction
#        autonome identifiée dans ce fichier.
# E3.9 : analyse détaillée des erreurs de classement.
# Les versions historiques, doublons et points d’entrée commentés sont conservés.


# ============================================================================
# 00 | Imports et configuration initiale
# ============================================================================

import argparse
import json
import math
from collections import Counter
from pathlib import Path
from statistics import mean
from time import perf_counter
import json
import math
from sentence_transformers import CrossEncoder

from src.services.rag import (
    get_vector_store,
    build_bm25_index,
    lexical_search,
    hybrid_search,
    enrich_query
)


MODEL_NAME = "cross-encoder/ms-marco-MiniLM-L-6-v2"

TOP_K = 5
CANDIDATE_K = 30
CANDIDATE_DEPTHS = (5, 10, 15, 20, 30)

ALPHAS = (0.10, 0.25, 0.50, 0.70, 0.80)

RRF_C = 10
RRF_C_VALUES = (1, 5, 10, 20, 30, 60)



CE_METRICS = (
    "recall@5",
    "hit@5",
    "precision@5",
    "mrr@5",
    "ndcg@5",
    "candidate_recall",
    "candidate_count",
)




ROOT = Path(__file__).resolve().parent

METHODS = ("vector", "lexical", "hybrid")

# METRICS = (
#     "recall@1",
#     "recall@3",
#     "recall@5",
#     "recall@10",
#     "recall@15",
#     "recall@20",
#     "recall@30",
#     "recall_final",
#     "precision@5",
#     "hit@5",
#     "mrr@5",
#     "ndcg@5",
#     "documents",
#     "latency_ms",
# )



# ============================================================================
# 01 | E1 / E2 / E3.1 — Baseline, enrichissement et profondeur de récupération
# ============================================================================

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


# ============================================================================
# 02 | E3.2 / E3.3 — Fusion RRF et étude du paramètre c
# ============================================================================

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


# ============================================================================
# 03 | E3.4 — Reclassement par cross-encoder sur l’union
# ============================================================================

import json
import math

from pathlib import Path
from statistics import mean
from time import perf_counter

from sentence_transformers import CrossEncoder


ROOT = Path(__file__).resolve().parent

MODEL_NAME = "cross-encoder/ms-marco-MiniLM-L-6-v2"

TOP_K = 5
CANDIDATE_K = 30

METRICS = (
    "recall@5",
    "hit@5",
    "precision@5",
    "mrr@5",
    "ndcg@5",
    "candidate_recall",
    "candidate_count",
    "latency_ms",
)


def load_indexed_chunks() -> dict[str, str]:

    with open(
        ROOT / "indexed_chunks.json",
        "r",
        encoding="utf-8"
    ) as f:
        data = json.load(f)

    return {
        chunk["chunk_id"]: chunk["content"]
        for chunk in data
    }


def cross_encoder_reranking(
    question: str,
    vectors_ids: list[str],
    lexical_ids: list[str],
    indexed_chunks: dict[str, str],
    model: CrossEncoder,
    k: int = 5,
) -> list[tuple[str, float]]:

    # Union et déduplication des candidats
    candidate_ids = list(
        dict.fromkeys(vectors_ids + lexical_ids)
    )

    if not candidate_ids:
        return []

    # Construction des paires question-passage
    pairs = [
        (question, indexed_chunks[chunk_id])
        for chunk_id in candidate_ids
    ]

    # Calcul des scores de pertinence
    scores = model.predict(
        pairs,
        batch_size=16,
        show_progress_bar=False,
    )

    # Association des identifiants et des scores
    ranked_chunks = [
        (chunk_id, float(score))
        for chunk_id, score in zip(
            candidate_ids,
            scores,
            strict=True
        )
    ]

    # Classement décroissant
    ranked_chunks.sort(
        key=lambda item: item[1],
        reverse=True
    )

    return ranked_chunks[:k]


def evaluate_ids(
    chunks: list[str],
    expected: set[str],
) -> dict:

    if not expected:
        raise ValueError("No expected chunks")

    chunks = chunks[:TOP_K]

    hits = [
        int(chunk_id in expected)
        for chunk_id in chunks
    ]

    recall = sum(hits) / len(expected)

    precision = sum(hits) / TOP_K

    hit = int(any(hits))

    mrr = next(
        (
            1 / (i + 1)
            for i, value in enumerate(hits)
            if value
        ),
        0.0
    )

    dcg = sum(
        value / math.log2(i + 2)
        for i, value in enumerate(hits)
    )

    idcg = sum(
        1 / math.log2(i + 2)
        for i in range(
            min(TOP_K, len(expected))
        )
    )

    return {
        "recall@5": recall,
        "hit@5": hit,
        "precision@5": precision,
        "mrr@5": mrr,
        "ndcg@5": dcg / idcg if idcg else 0.0,
    }


def summarize_results(rows: list[dict]) -> dict:

    if not rows:
        return {}

    return {
        metric: mean(
            row[metric] for row in rows
        )
        for metric in METRICS
    }


def test_cross_encoder_benchmark():

    results = {}

    # Chargement des contenus des chunks
    indexed_chunks = load_indexed_chunks()

    # Chargement des résultats de E3.1
    with open(
        ROOT / "benchmark_results_candidate_depth_recall30_development.json",
        "r",
        encoding="utf-8"
    ) as f:
        data = json.load(f)

    # Chargement unique du modèle
    print(f"Loading model: {MODEL_NAME}")

    model = CrossEncoder(
        MODEL_NAME,
        device="cpu",
        max_length=512,
    )

    # Warm-up du modèle avant les mesures
    model.predict(
        [("What is a compressor?",
          "A compressor increases air pressure.")],
        show_progress_bar=False,
    )

    for i, row in enumerate(
        data["questions"],
        start=1
    ):

        question = row["question"]

        vector_ids = row["methods"]["vector"][
            "retrieved_chunk_ids"
        ][:CANDIDATE_K]

        lexical_ids = row["methods"]["lexical"][
            "retrieved_chunk_ids"
        ][:CANDIDATE_K]

        expected = set(row["expected_chunk_ids"])

        if not expected:
            continue

        candidate_ids = (
            set(vector_ids) | set(lexical_ids)
        )

        candidate_recall = (
            len(candidate_ids & expected)
            / len(expected)
        )

        # Reranking et mesure de la latence
        start = perf_counter()

        ranked_chunks = cross_encoder_reranking(
            question=question,
            vectors_ids=vector_ids,
            lexical_ids=lexical_ids,
            indexed_chunks=indexed_chunks,
            model=model,
            k=TOP_K,
        )

        latency_ms = (
            perf_counter() - start
        ) * 1000

        retrieved_ids = [
            chunk_id
            for chunk_id, score in ranked_chunks
        ]

        metrics = evaluate_ids(
            chunks=retrieved_ids,
            expected=expected,
        )

        results[row["id"]] = {
            "question": question,
            "coverage_status": row["coverage_status"],
            "category": row["category"],
            "difficulty": row["difficulty"],
            **metrics,
            "candidate_recall": candidate_recall,
            "candidate_count": len(candidate_ids),
            "latency_ms": latency_ms,
            "retrieved_chunk_ids": retrieved_ids,
            "expected_chunk_ids": sorted(expected),
            "missing_at_5": sorted(
                expected - set(retrieved_ids)
            ),
            "reranking_scores": [
                {
                    "chunk_id": chunk_id,
                    "score": score,
                }
                for chunk_id, score in ranked_chunks
            ],
        }

        print(
            f"[{i}/{len(data['questions'])}] "
            f"{row['id']} | "
            f"Recall@5: {metrics['recall@5']:.2%} | "
            f"Candidates: {len(candidate_ids)} | "
            f"Latency: {latency_ms:.2f} ms"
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
        "all_evaluable": list(results.values()),
    }

    summary = {
        group: summarize_results(rows)
        for group, rows in groups.items()
    }

    # Résultats par catégorie
    categories = sorted({
        row["category"]
        for row in supported_results
    })

    by_category = {}

    for category in categories:

        rows = [
            row for row in supported_results
            if row["category"] == category
        ]

        by_category[category] = {
            "question_count": len(rows),
            "metrics": summarize_results(rows),
        }

    # Résultats par difficulté
    difficulties = sorted({
        row["difficulty"]
        for row in supported_results
    })

    by_difficulty = {}

    for difficulty in difficulties:

        rows = [
            row for row in supported_results
            if row["difficulty"] == difficulty
        ]

        by_difficulty[difficulty] = {
            "question_count": len(rows),
            "metrics": summarize_results(rows),
        }

    # Affichage des résultats globaux
    for group, values in summary.items():

        print(f"\n--- {group.upper()} ---")

        for metric, value in values.items():

            if metric == "latency_ms":
                print(f"{metric}: {value:.2f} ms")

            elif metric == "candidate_count":
                print(f"{metric}: {value:.2f}")

            else:
                print(f"{metric}: {value:.2%}")

    output = {
        "experiment": "cross_encoder",
        "split": data["split"],
        "model": MODEL_NAME,
        "device": "cpu",
        "candidate_k": CANDIDATE_K,
        "top_k": TOP_K,
        "summary": summary,
        "by_category": by_category,
        "by_difficulty": by_difficulty,
        "questions": results,
    }

    output_path = (
        ROOT / "benchmark_results_cross_encoder_development.json"
    )

    with open(
        output_path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            output,
            f,
            indent=2,
            ensure_ascii=False
        )

    print(f"\nResults saved to: {output_path}")

    return output



# ============================================================================
# 04 | E3.5 — Cache des scores et étude de profondeur du cross-encoder
# ============================================================================

def compute_cross_encoder_scores(
    question: str,
    candidate_ids: list[str],
    indexed_chunks: dict[str, str],
    model: CrossEncoder,
) -> dict[str, float]:

    if not candidate_ids:
        return {}

    pairs = [
        (question, indexed_chunks[chunk_id])
        for chunk_id in candidate_ids
    ]

    scores = model.predict(
        pairs,
        batch_size=16,
        show_progress_bar=False,
    )

    return {
        chunk_id: float(score)
        for chunk_id, score in zip(
            candidate_ids,
            scores,
            strict=True,
        )
    }


def generate_cross_encoder_cache():

    indexed_chunks = load_indexed_chunks()

    input_path = (
        ROOT
        / "benchmark_results_candidate_depth_recall30_development.json"
    )

    with open(input_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    model = CrossEncoder(
        MODEL_NAME,
        device="cpu",
        max_length=512,
    )

    # Warm-up
    model.predict(
        [
            (
                "What is a compressor?",
                "A compressor increases air pressure.",
            )
        ],
        show_progress_bar=False,
    )

    results = {}

    for i, row in enumerate(data["questions"], start=1):

        expected = set(row["expected_chunk_ids"])

        if not expected:
            continue

        vector_ids = row["methods"]["vector"][
            "retrieved_chunk_ids"
        ][:CANDIDATE_K]

        lexical_ids = row["methods"]["lexical"][
            "retrieved_chunk_ids"
        ][:CANDIDATE_K]

        candidate_ids = list(
            dict.fromkeys(vector_ids + lexical_ids)
        )

        start = perf_counter()

        scores = compute_cross_encoder_scores(
            question=row["question"],
            candidate_ids=candidate_ids,
            indexed_chunks=indexed_chunks,
            model=model,
        )

        latency_ms = (perf_counter() - start) * 1000

        results[row["id"]] = {
            "question": row["question"],
            "coverage_status": row["coverage_status"],
            "category": row["category"],
            "difficulty": row["difficulty"],
            "expected_chunk_ids": sorted(expected),
            "vector_ids": vector_ids,
            "lexical_ids": lexical_ids,
            "candidate_ids": candidate_ids,
            "candidate_count": len(candidate_ids),
            "cross_encoder_scores": scores,
            "inference_latency_ms": latency_ms,
        }

        print(
            f"[{i}/{len(data['questions'])}] "
            f"{row['id']} | "
            f"Candidates: {len(candidate_ids)} | "
            f"Latency: {latency_ms:.2f} ms"
        )

    output = {
        "experiment": "cross_encoder_cache",
        "split": data["split"],
        "model": MODEL_NAME,
        "device": "cpu",
        "candidate_k": CANDIDATE_K,
        "questions": results,
    }

    output_path = (
        ROOT / "cross_encoder_scores_development.json"
    )

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(
            output,
            f,
            indent=2,
            ensure_ascii=False,
        )

    print(f"\nScores saved to: {output_path}")

    return output


def rerank_from_scores(
    candidate_ids: list[str],
    scores: dict[str, float],
    k: int = 5,
) -> list[str]:

    ranked_ids = sorted(
        candidate_ids,
        key=lambda chunk_id: scores[chunk_id],
        reverse=True,
    )

    return ranked_ids[:k]


def evaluate_configuration(
    candidate_ids: list[str],
    expected: set[str],
    scores: dict[str, float],
) -> dict:

    candidate_recall = (
        len(set(candidate_ids) & expected)
        / len(expected)
    )

    before_ids = candidate_ids[:TOP_K]

    after_ids = rerank_from_scores(
        candidate_ids=candidate_ids,
        scores=scores,
        k=TOP_K,
    )

    before_metrics = evaluate_ids(
        chunks=before_ids,
        expected=expected,
    )

    after_metrics = evaluate_ids(
        chunks=after_ids,
        expected=expected,
    )

    common_metrics = {
        "candidate_recall": candidate_recall,
        "candidate_count": len(candidate_ids),
    }

    return {
        "before_reranking": {
            **before_metrics,
            **common_metrics,
            "retrieved_chunk_ids": before_ids,
        },
        "after_reranking": {
            **after_metrics,
            **common_metrics,
            "retrieved_chunk_ids": after_ids,
        },
        "recall_gain": (
            after_metrics["recall@5"]
            - before_metrics["recall@5"]
        ),
    }


def evaluate_cross_encoder_depths():

    input_path = (
        ROOT / "cross_encoder_scores_development.json"
    )

    with open(input_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    results = {}

    for question_id, row in data["questions"].items():

        expected = set(row["expected_chunk_ids"])

        scores = row["cross_encoder_scores"]

        vector_ids = row["vector_ids"]
        lexical_ids = row["lexical_ids"]

        rrf_ids = reciprocal_rank_fusion(
            vectors_ids=vector_ids,
            lexical_ids=lexical_ids,
            c=RRF_C,
        )

        retrievers = {
            "vector": vector_ids,
            "lexical": lexical_ids,
            "rrf": rrf_ids,
        }

        configurations = {}

        for method, ranked_ids in retrievers.items():

            configurations[method] = {}

            for depth in CANDIDATE_DEPTHS:

                candidate_ids = ranked_ids[:depth]

                if len(candidate_ids) != depth:
                    raise ValueError(
                        f"{question_id}: "
                        f"{method} returned "
                        f"{len(candidate_ids)} candidates "
                        f"instead of {depth}"
                    )

                configurations[method][str(depth)] = (
                    evaluate_configuration(
                        candidate_ids=candidate_ids,
                        expected=expected,
                        scores=scores,
                    )
                )

        # Reference: full union
        # RRF ordering before cross-encoder
        configurations["union"] = {
            "full": evaluate_configuration(
                candidate_ids=rrf_ids,
                expected=expected,
                scores=scores,
            )
        }

        results[question_id] = {
            "question": row["question"],
            "coverage_status": row["coverage_status"],
            "category": row["category"],
            "difficulty": row["difficulty"],
            "configurations": configurations,
        }

    return results



def summarize_ce_configurations(
    rows: list[dict],
) -> dict:

    if not rows:
        return {}

    summary = {}

    configurations = rows[0]["configurations"]

    for method, depths in configurations.items():

        summary[method] = {}

        for depth in depths:

            summary[method][depth] = {}

            for stage in (
                "before_reranking",
                "after_reranking",
            ):

                summary[method][depth][stage] = {
                    metric: mean(
                        row["configurations"]
                        [method][depth][stage][metric]
                        for row in rows
                    )
                    for metric in CE_METRICS
                }

            summary[method][depth]["recall_gain"] = mean(
                row["configurations"]
                [method][depth]["recall_gain"]
                for row in rows
            )

    return summary



def print_ce_depth_summary(
    title: str,
    summary: dict,
):

    print(f"\n{'=' * 100}")
    print(title)
    print("=" * 100)

    print(
        f"{'Method':<10}"
        f"{'K':>6}"
        f"{'Cand. R':>10}"
        f"{'Before':>10}"
        f"{'Recall@5':>10}"
        f"{'Hit@5':>10}"
        f"{'Prec@5':>10}"
        f"{'MRR@5':>10}"
        f"{'nDCG@5':>10}"
        f"{'Gain':>10}"
    )

    for method, depths in summary.items():

        for depth, values in depths.items():

            before = values["before_reranking"]
            after = values["after_reranking"]

            gain = values["recall_gain"] * 100

            print(
                f"{method:<10}"
                f"{depth:>6}"
                f"{after['candidate_recall']:>10.2%}"
                f"{before['recall@5']:>10.2%}"
                f"{after['recall@5']:>10.2%}"
                f"{after['hit@5']:>10.2%}"
                f"{after['precision@5']:>10.2%}"
                f"{after['mrr@5']:>10.2%}"
                f"{after['ndcg@5']:>10.2%}"
                f"{gain:>+9.2f}"
            )



def test_cross_encoder_depth_benchmark():

    results = evaluate_cross_encoder_depths()

    supported_results = [
        row
        for row in results.values()
        if row["coverage_status"] == "supported"
    ]

    partial_results = [
        row
        for row in results.values()
        if row["coverage_status"] == "partial"
    ]

    groups = {
        "supported": supported_results,
        "partial": partial_results,
        "all_evaluable": list(results.values()),
    }

    summary = {
        group: summarize_ce_configurations(rows)
        for group, rows in groups.items()
    }

    by_category = {}

    categories = sorted({
        row["category"]
        for row in supported_results
    })

    for category in categories:

        rows = [
            row
            for row in supported_results
            if row["category"] == category
        ]

        by_category[category] = {
            "question_count": len(rows),
            "metrics": summarize_ce_configurations(rows),
        }

    by_difficulty = {}

    difficulties = sorted({
        row["difficulty"]
        for row in supported_results
    })

    for difficulty in difficulties:

        rows = [
            row
            for row in supported_results
            if row["difficulty"] == difficulty
        ]

        by_difficulty[difficulty] = {
            "question_count": len(rows),
            "metrics": summarize_ce_configurations(rows),
        }

    for group, values in summary.items():

        print_ce_depth_summary(
            title=group.upper(),
            summary=values,
        )

    output = {
        "experiment": "cross_encoder_depth",
        "split": "development",
        "model": MODEL_NAME,
        "candidate_depths": list(CANDIDATE_DEPTHS),
        "rrf_c": RRF_C,
        "top_k": TOP_K,
        "summary": summary,
        "by_category": by_category,
        "by_difficulty": by_difficulty,
        "questions": results,
    }

    output_path = (
        ROOT
        / "benchmark_results_cross_encoder_depth_development.json"
    )

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(
            output,
            f,
            indent=2,
            ensure_ascii=False,
        )

    print(f"\nResults saved to: {output_path}")

    return output



# ============================================================================
# 05 | E3.6 — RRF pondéré : influence de alpha
# ============================================================================

def weighted_reciprocal_rank_fusion(
    vectors_ids: list[str],
    lexical_ids: list[str],
    alpha: float = 0.5,
    c: int = 10,
) -> list[str]:

    if not 0 <= alpha <= 1:
        raise ValueError("Alpha must be between 0 and 1")

    if c <= 0:
        raise ValueError("c must be positive")

    scores = {}

    for i, chunk_id in enumerate(vectors_ids):
        scores[chunk_id] = (
            scores.get(chunk_id, 0)
            + (1 - alpha) / (c + i + 1)
        )

    for i, chunk_id in enumerate(lexical_ids):
        scores[chunk_id] = (
            scores.get(chunk_id, 0)
            + alpha / (c + i + 1)
        )

    return sorted(
        scores,
        key=scores.get,
        reverse=True,
    )


def evaluate_weighted_rrf() -> dict:

    path = ROOT / "cross_encoder_scores_development.json"

    with path.open(encoding="utf-8") as f:
        data = json.load(f)

    results = {}

    for question_id, row in data["questions"].items():

        expected = set(row["expected_chunk_ids"])

        if not expected:
            continue

        vector_ids = row["vector_ids"][:CANDIDATE_K]
        lexical_ids = row["lexical_ids"][:CANDIDATE_K]

        candidates = set(vector_ids) | set(lexical_ids)

        candidate_recall = (
            len(candidates & expected) / len(expected)
        )

        configurations = {}

        for alpha in ALPHAS:

            ranked_ids = weighted_reciprocal_rank_fusion(
                vectors_ids=vector_ids,
                lexical_ids=lexical_ids,
                alpha=alpha,
                c=RRF_C,
            )

            # Vérification de la conservation des candidats
            if set(ranked_ids) != candidates:
                raise ValueError(
                    f"Candidate pool changed for {question_id}"
                )

            retrieved_ids = ranked_ids[:TOP_K]

            metrics = evaluate_ids(
                retrieved_ids,
                expected,
            )

            configurations[str(alpha)] = {
                **metrics,
                "candidate_recall": candidate_recall,
                "candidate_count": len(candidates),
                "retrieved_chunk_ids": retrieved_ids,
                "missing_at_5": sorted(
                    expected - set(retrieved_ids)
                ),
            }

        results[question_id] = {
            "question": row["question"],
            "coverage_status": row["coverage_status"],
            "category": row["category"],
            "difficulty": row["difficulty"],
            "expected_chunk_ids": sorted(expected),
            "configurations": configurations,
        }

    return results


def summarize_weighted_rrf(rows: list[dict]) -> dict:

    if not rows:
        return {}

    summary = {}

    for alpha in ALPHAS:

        key = str(alpha)

        summary[key] = {
            metric: mean(
                row["configurations"][key][metric]
                for row in rows
            )
            for metric in CE_METRICS
        }

    return summary


def print_weighted_rrf_summary(
    title: str,
    rows: list[dict],
    summary: dict,
) -> None:

    print(f"\n{title}")
    print(f"Questions: {len(rows)}")

    if not summary:
        return

    baseline = summary["0.5"]["recall@5"]

    print(
        f"{'Alpha':>7}"
        f"{'Cand.R':>10}"
        f"{'Recall@5':>12}"
        f"{'Hit@5':>10}"
        f"{'Prec@5':>10}"
        f"{'MRR@5':>10}"
        f"{'nDCG@5':>10}"
        f"{'Gain (pp)':>12}"
    )

    for alpha in ALPHAS:

        metrics = summary[str(alpha)]

        gain = (
            metrics["recall@5"] - baseline
        ) * 100

        print(
            f"{alpha:>7.2f}"
            f"{metrics['candidate_recall']:>10.2%}"
            f"{metrics['recall@5']:>12.2%}"
            f"{metrics['hit@5']:>10.2%}"
            f"{metrics['precision@5']:>10.2%}"
            f"{metrics['mrr@5']:>10.2%}"
            f"{metrics['ndcg@5']:>10.2%}"
            f"{gain:>+12.2f}"
        )

def test_weighted_rrf_benchmark() -> None:

    results = evaluate_weighted_rrf()

    rows = list(results.values())

    supported = [
        row for row in rows
        if row["coverage_status"] == "supported"
    ]

    partial = [
        row for row in rows
        if row["coverage_status"] == "partial"
    ]

    groups = {
        "supported": supported,
        "partial": partial,
        "all_evaluable": rows,
    }

    summaries = {}

    for name, group in groups.items():

        summary = summarize_weighted_rrf(group)

        summaries[name] = summary

        print_weighted_rrf_summary(
            name.upper(),
            group,
            summary,
        )

    categories = sorted({
        row["category"] for row in supported
    })

    difficulties = sorted({
        row["difficulty"] for row in supported
    })

    by_category = {
        category: summarize_weighted_rrf([
            row for row in supported
            if row["category"] == category
        ])
        for category in categories
    }

    by_difficulty = {
        difficulty: summarize_weighted_rrf([
            row for row in supported
            if row["difficulty"] == difficulty
        ])
        for difficulty in difficulties
    }

    output = {
        "experiment": "weighted_rrf",
        "split": "development",
        "c": RRF_C,
        "alphas": list(ALPHAS),
        "candidate_k": CANDIDATE_K,
        "top_k": TOP_K,
        "summary": summaries,
        "by_category": by_category,
        "by_difficulty": by_difficulty,
        "questions": results,
    }

    output_path = (
        ROOT / "benchmark_results_weighted_rrf_development.json"
    )

    with output_path.open("w", encoding="utf-8") as f:
        json.dump(
            output,
            f,
            indent=2,
            ensure_ascii=False,
        )

    print(f"\nResults saved to {output_path}")



# ============================================================================
# 06 | E3.7 — Grille conjointe c / alpha et oracle
# ============================================================================

def evaluate_rrf_grid() -> dict:

    path = ROOT / "cross_encoder_scores_development.json"

    with path.open(encoding="utf-8") as f:
        data = json.load(f)

    results = {}

    for question_id, row in data["questions"].items():

        expected = set(row["expected_chunk_ids"])

        if not expected:
            continue

        vector_ids = row["vector_ids"][:30]
        lexical_ids = row["lexical_ids"][:30]

        candidates = set(vector_ids) | set(lexical_ids)

        candidate_recall = (
            len(candidates & expected) / len(expected)
        )

        configurations = {}

        for c in RRF_C_VALUES:

            configurations[str(c)] = {}

            for alpha in ALPHAS:

                ranked_ids = weighted_reciprocal_rank_fusion(
                    vectors_ids=vector_ids,
                    lexical_ids=lexical_ids,
                    alpha=alpha,
                    c=c,
                )

                if set(ranked_ids) != candidates:
                    raise ValueError(
                        f"Candidate pool changed for {question_id}"
                    )

                retrieved_ids = ranked_ids[:5]

                metrics = evaluate_ids(
                    retrieved_ids,
                    expected,
                )

                configurations[str(c)][str(alpha)] = {
                    **metrics,
                    "candidate_recall": candidate_recall,
                    "candidate_count": len(candidates),
                    "retrieved_chunk_ids": retrieved_ids,
                    "missing_at_5": sorted(
                        expected - set(retrieved_ids)
                    ),
                }

        results[question_id] = {
            "question": row["question"],
            "coverage_status": row["coverage_status"],
            "category": row["category"],
            "difficulty": row["difficulty"],
            "expected_chunk_ids": sorted(expected),
            "configurations": configurations,
        }

    return results


def summarize_rrf_grid(rows: list[dict]) -> dict:

    if not rows:
        return {}

    summary = {}

    for c in RRF_C_VALUES:

        c_key = str(c)

        summary[c_key] = {}

        for alpha in ALPHAS:

            alpha_key = str(alpha)

            summary[c_key][alpha_key] = {
                metric: mean(
                    row["configurations"][c_key][alpha_key][metric]
                    for row in rows
                )
                for metric in CE_METRICS
            }

    return summary


def rank_rrf_configurations(summary: dict) -> list[dict]:

    configurations = []

    for c_key, alpha_results in summary.items():

        for alpha_key, metrics in alpha_results.items():

            configurations.append({
                "c": int(c_key),
                "alpha": float(alpha_key),
                **metrics,
            })

    return sorted(
        configurations,
        key=lambda row: (
            row["recall@5"],
            row["ndcg@5"],
            row["mrr@5"],
        ),
        reverse=True,
    )


def print_rrf_grid(
    title: str,
    rows: list[dict],
    summary: dict,
) -> None:

    print(f"\n{title}")
    print(f"Questions: {len(rows)}")

    if not summary:
        return

    print("\nRECALL@5 GRID\n")

    print(
        f"{'c / alpha':>12}"
        + "".join(
            f"{alpha:>12.0%}"
            for alpha in ALPHAS
        )
    )

    for c in RRF_C_VALUES:

        print(
            f"{c:>12}"
            + "".join(
                f"{summary[str(c)][str(alpha)]['recall@5']:>12.2%}"
                for alpha in ALPHAS
            )
        )

    ranked = rank_rrf_configurations(summary)

    baseline = summary["10"]["0.5"]["recall@5"]

    print("\nRANKED CONFIGURATIONS\n")

    print(
        f"{'Rank':>5}"
        f"{'c':>5}"
        f"{'Alpha':>8}"
        f"{'Cand.R':>10}"
        f"{'Recall@5':>12}"
        f"{'Hit@5':>10}"
        f"{'Prec@5':>10}"
        f"{'MRR@5':>10}"
        f"{'nDCG@5':>10}"
        f"{'Gain (pp)':>12}"
    )

    for i, row in enumerate(ranked, start=1):

        gain = (
            row["recall@5"] - baseline
        ) * 100

        print(
            f"{i:>5}"
            f"{row['c']:>5}"
            f"{row['alpha']:>8.0%}"
            f"{row['candidate_recall']:>10.2%}"
            f"{row['recall@5']:>12.2%}"
            f"{row['hit@5']:>10.2%}"
            f"{row['precision@5']:>10.2%}"
            f"{row['mrr@5']:>10.2%}"
            f"{row['ndcg@5']:>10.2%}"
            f"{gain:>+12.2f}"
        )

    best = ranked[0]

    print("\nBEST CONFIGURATION")

    print(f"c: {best['c']}")
    print(f"Alpha: {best['alpha']:.0%}")
    print(f"Recall@5: {best['recall@5']:.2%}")


def compute_rrf_grid_oracle(rows: list[dict]) -> float:

    if not rows:
        return 0.0

    return mean(
        max(
            row["configurations"][str(c)][str(alpha)]["recall@5"]
            for c in RRF_C_VALUES
            for alpha in ALPHAS
        )
        for row in rows
    )

def test_rrf_grid_benchmark() -> None:

    results = evaluate_rrf_grid()

    rows = list(results.values())

    supported = [
        row for row in rows
        if row["coverage_status"] == "supported"
    ]

    partial = [
        row for row in rows
        if row["coverage_status"] == "partial"
    ]

    groups = {
        "supported": supported,
        "partial": partial,
        "all_evaluable": rows,
    }

    summaries = {}
    rankings = {}
    oracle_recalls = {}

    for name, group in groups.items():

        summary = summarize_rrf_grid(group)

        summaries[name] = summary

        rankings[name] = rank_rrf_configurations(summary)

        oracle_recalls[name] = compute_rrf_grid_oracle(group)

        print_rrf_grid(
            name.upper(),
            group,
            summary,
        )

        print(
            f"Oracle recall@5: "
            f"{oracle_recalls[name]:.2%}"
        )

    categories = sorted({
        row["category"] for row in supported
    })

    difficulties = sorted({
        row["difficulty"] for row in supported
    })

    by_category = {
        category: summarize_rrf_grid([
            row for row in supported
            if row["category"] == category
        ])
        for category in categories
    }

    by_difficulty = {
        difficulty: summarize_rrf_grid([
            row for row in supported
            if row["difficulty"] == difficulty
        ])
        for difficulty in difficulties
    }

    output = {
        "experiment": "weighted_rrf_grid",
        "split": "development",
        "c_values": list(RRF_C_VALUES),
        "alphas": list(ALPHAS),
        "candidate_k": 30,
        "top_k": 5,
        "configuration_count": (
            len(RRF_C_VALUES) * len(ALPHAS)
        ),
        "summary": summaries,
        "rankings": rankings,
        "oracle_recalls": oracle_recalls,
        "by_category": by_category,
        "by_difficulty": by_difficulty,
        "questions": results,
    }

    output_path = (
        ROOT / "benchmark_results_rrf_grid_development.json"
    )

    with output_path.open("w", encoding="utf-8") as f:
        json.dump(
            output,
            f,
            indent=2,
            ensure_ascii=False,
        )

    print(f"\nResults saved to {output_path}")


# ============================================================================
# 07 | E3.9 — Analyse des erreurs de classement
# ============================================================================

def load_indexed_chunks() -> dict:

    path = ROOT / "indexed_chunks.json"

    with path.open(encoding="utf-8") as f:
        chunks = json.load(f)

    return {
        chunk["chunk_id"]: {
            "content": chunk["content"],
            "metadata": chunk.get("metadata", {}),
        }
        for chunk in chunks
    }

def compute_rrf_scores(
    vector_ids: list[str],
    lexical_ids: list[str],
    c: int = 10,
) -> dict[str, float]:

    scores = {}

    for ids in (vector_ids, lexical_ids):

        for rank, chunk_id in enumerate(ids, start=1):

            scores[chunk_id] = (
                scores.get(chunk_id, 0.0)
                + 1 / (c + rank)
            )

    return scores

def build_rank_mapping(
    ranked_ids: list[str],
) -> dict[str, int]:

    return {
        chunk_id: rank
        for rank, chunk_id in enumerate(
            ranked_ids,
            start=1,
        )
    }

def build_chunk_profile(
    chunk_id: str,
    expected: set[str],
    indexed_chunks: dict,
    vector_ranks: dict,
    lexical_ranks: dict,
    rrf_ranks: dict,
    ce_ranks: dict,
    rrf_scores: dict,
    ce_scores: dict,
) -> dict:

    chunk = indexed_chunks[chunk_id]

    return {
        "chunk_id": chunk_id,

        "is_expected": chunk_id in expected,

        "title": chunk["metadata"].get("title"),

        "content": chunk["content"],

        "metadata": chunk["metadata"],

        "ranks": {
            "vector": vector_ranks.get(chunk_id),
            "bm25": lexical_ranks.get(chunk_id),
            "rrf": rrf_ranks.get(chunk_id),
            "cross_encoder": ce_ranks.get(chunk_id),
        },

        "scores": {
            "rrf": rrf_scores.get(chunk_id),
            "cross_encoder": ce_scores.get(chunk_id),
        },

        "retrieved_by": {
            "vector": chunk_id in vector_ranks,
            "bm25": chunk_id in lexical_ranks,
        },
    }

def analyze_ranking_errors(
    ranked_ids: list[str],
    scores: dict[str, float],
    expected: set[str],
    candidates: set[str],
    profiles: dict,
    top_k: int = 5,
) -> dict:

    selected_ids = ranked_ids[:top_k]

    selected = set(selected_ids)

    available_expected = expected & candidates

    missed_expected = available_expected - selected

    unavailable_expected = expected - candidates

    cutoff_score = (
        scores[selected_ids[-1]]
        if selected_ids
        else None
    )

    missed_profiles = []

    for chunk_id in sorted(missed_expected):

        profile = profiles[chunk_id]

        missed_profiles.append({
            **profile,

            "score_gap_to_top_k": (
                cutoff_score - scores[chunk_id]
                if cutoff_score is not None
                else None
            ),
        })

    return {
        "recall@5": (
            len(selected & expected) / len(expected)
        ),

        "candidate_recall": (
            len(available_expected) / len(expected)
        ),

        "ranking_loss": (
            len(missed_expected) / len(expected)
        ),

        "expected_count": len(expected),

        "expected_in_union_count": len(
            available_expected
        ),

        "expected_in_top5_count": len(
            selected & expected
        ),

        "ranking_error_count": len(
            missed_expected
        ),

        "retrieval_error_count": len(
            unavailable_expected
        ),

        "cutoff_score": cutoff_score,

        "missed_expected_chunks": missed_profiles,

        "unavailable_expected_chunk_ids": sorted(
            unavailable_expected
        ),

        "top5_chunks": [
            profiles[chunk_id]
            for chunk_id in selected_ids
        ],

        "non_annotated_top5_chunks": [
            profiles[chunk_id]
            for chunk_id in selected_ids
            if chunk_id not in expected
        ],
    }

def evaluate_ranking_errors() -> dict:

    path = ROOT / "cross_encoder_scores_development.json"

    with path.open(encoding="utf-8") as f:
        data = json.load(f)

    indexed_chunks = load_indexed_chunks()

    results = {}

    for question_id, row in data["questions"].items():

        expected = set(row["expected_chunk_ids"])

        if not expected:
            continue

        vector_ids = row["vector_ids"][:CANDIDATE_K]

        lexical_ids = row["lexical_ids"][:CANDIDATE_K]

        candidate_ids = list(
            dict.fromkeys(vector_ids + lexical_ids)
        )

        candidates = set(candidate_ids)

        ce_scores = row["cross_encoder_scores"]

        # Vérification de l'intégrité des données

        if candidates != set(row["candidate_ids"]):
            raise ValueError(
                f"Candidate pool mismatch: {question_id}"
            )

        if candidates != set(ce_scores):
            raise ValueError(
                f"Cross-encoder scores mismatch: "
                f"{question_id}"
            )

        missing_chunks = (
            candidates | expected
        ) - set(indexed_chunks)

        if missing_chunks:
            raise ValueError(
                f"Unknown chunks for {question_id}: "
                f"{missing_chunks}"
            )

        # Reconstruction du classement RRF

        rrf_scores = compute_rrf_scores(
            vector_ids,
            lexical_ids,
            c=RRF_C,
        )

        rrf_ids = sorted(
            rrf_scores,
            key=rrf_scores.get,
            reverse=True,
        )

        # Reconstruction du classement cross-encoder

        ce_ids = sorted(
            candidate_ids,
            key=ce_scores.get,
            reverse=True,
        )

        # Construction des mappings de rangs

        vector_ranks = build_rank_mapping(vector_ids)

        lexical_ranks = build_rank_mapping(lexical_ids)

        rrf_ranks = build_rank_mapping(rrf_ids)

        ce_ranks = build_rank_mapping(ce_ids)

        # Profil complet de chaque candidat

        profiles = {
            chunk_id: build_chunk_profile(
                chunk_id=chunk_id,
                expected=expected,
                indexed_chunks=indexed_chunks,
                vector_ranks=vector_ranks,
                lexical_ranks=lexical_ranks,
                rrf_ranks=rrf_ranks,
                ce_ranks=ce_ranks,
                rrf_scores=rrf_scores,
                ce_scores=ce_scores,
            )
            for chunk_id in candidate_ids
        }

        # Analyse des deux méthodes

        rrf_analysis = analyze_ranking_errors(
            ranked_ids=rrf_ids,
            scores=rrf_scores,
            expected=expected,
            candidates=candidates,
            profiles=profiles,
            top_k=TOP_K,
        )

        ce_analysis = analyze_ranking_errors(
            ranked_ids=ce_ids,
            scores=ce_scores,
            expected=expected,
            candidates=candidates,
            profiles=profiles,
            top_k=TOP_K,
        )

        # Comparaison des erreurs

        rrf_missed = {
            chunk["chunk_id"]
            for chunk in rrf_analysis[
                "missed_expected_chunks"
            ]
        }

        ce_missed = {
            chunk["chunk_id"]
            for chunk in ce_analysis[
                "missed_expected_chunks"
            ]
        }

        results[question_id] = {
            "question": row["question"],

            "coverage_status": row["coverage_status"],

            "category": row["category"],

            "difficulty": row["difficulty"],

            "candidate_count": len(candidates),

            "expected_chunk_ids": sorted(expected),

            "expected_chunks": [
                profiles[chunk_id]
                if chunk_id in candidates
                else {
                    "chunk_id": chunk_id,
                    "is_expected": True,
                    "present_in_union": False,
                    **indexed_chunks[chunk_id],
                }
                for chunk_id in sorted(expected)
            ],

            "rrf": rrf_analysis,

            "cross_encoder": ce_analysis,

            "comparison": {
                "missed_by_both": sorted(
                    rrf_missed & ce_missed
                ),

                "recovered_by_cross_encoder": sorted(
                    rrf_missed - ce_missed
                ),

                "recovered_by_rrf": sorted(
                    ce_missed - rrf_missed
                ),
            },

            "candidate_profiles": [
                profiles[chunk_id]
                for chunk_id in candidate_ids
            ],
        }

    return results


def summarize_ranking_errors(
    rows: list[dict],
    method: str,
) -> dict:

    if not rows:
        return {}

    missed_chunks = [
        chunk
        for row in rows
        for chunk in row[method][
            "missed_expected_chunks"
        ]
    ]

    retrieval_origins = Counter()

    for chunk in missed_chunks:

        vector = chunk["retrieved_by"]["vector"]

        bm25 = chunk["retrieved_by"]["bm25"]

        if vector and bm25:
            retrieval_origins["both"] += 1

        elif vector:
            retrieval_origins["vector_only"] += 1

        elif bm25:
            retrieval_origins["bm25_only"] += 1

    mean_ranks = {}

    for ranking in (
        "vector",
        "bm25",
        "rrf",
        "cross_encoder",
    ):

        ranks = [
            chunk["ranks"][ranking]
            for chunk in missed_chunks
            if chunk["ranks"][ranking] is not None
        ]

        mean_ranks[ranking] = (
            mean(ranks) if ranks else None
        )

    score_gaps = [
        chunk["score_gap_to_top_k"]
        for chunk in missed_chunks
        if chunk["score_gap_to_top_k"] is not None
    ]

    return {
        "question_count": len(rows),

        "mean_candidate_count": mean(
            row["candidate_count"]
            for row in rows
        ),

        "candidate_recall": mean(
            row[method]["candidate_recall"]
            for row in rows
        ),

        "recall@5": mean(
            row[method]["recall@5"]
            for row in rows
        ),

        "ranking_loss": mean(
            row[method]["ranking_loss"]
            for row in rows
        ),

        "questions_with_ranking_errors": sum(
            row[method]["ranking_error_count"] > 0
            for row in rows
        ),

        "questions_with_retrieval_errors": sum(
            row[method]["retrieval_error_count"] > 0
            for row in rows
        ),

        "total_missed_expected_chunks": len(
            missed_chunks
        ),

        "missed_chunk_retrieval_origins": dict(
            retrieval_origins
        ),

        "mean_ranks_of_missed_chunks": mean_ranks,

        "mean_score_gap_to_top5": (
            mean(score_gaps)
            if score_gaps
            else None
        ),
    }


def generate_ranking_error_report(
    results: dict,
) -> None:

    lines = [
        "# Ranking error analysis",
        "",
        "Development split — Supported questions",
        "",
    ]

    for question_id, row in results.items():

        if row["coverage_status"] != "supported":
            continue

        if not (
            row["rrf"]["ranking_error_count"]
            or row["cross_encoder"]["ranking_error_count"]
        ):
            continue

        lines.extend([
            "---",
            "",
            f"## {question_id} — {row['question']}",
            "",
            f"Category: {row['category']}",
            f"Difficulty: {row['difficulty']}",
            f"Candidates: {row['candidate_count']}",
            "",
        ])

        for method in ("rrf", "cross_encoder"):

            analysis = row[method]

            if not analysis["ranking_error_count"]:
                continue

            lines.extend([
                f"### {method.upper()}",
                "",
                f"Recall@5: {analysis['recall@5']:.2%}",
                (
                    f"Candidate recall: "
                    f"{analysis['candidate_recall']:.2%}"
                ),
                "",
                "#### Expected chunks missed",
                "",
            ])

            for chunk in analysis[
                "missed_expected_chunks"
            ]:

                lines.extend([
                    f"**{chunk['title']}**",
                    "",
                    f"Chunk ID: {chunk['chunk_id']}",
                    "",
                    f"Ranks: {chunk['ranks']}",
                    "",
                    f"Scores: {chunk['scores']}",
                    "",
                    (
                        f"Gap to top 5: "
                        f"{chunk['score_gap_to_top_k']}"
                    ),
                    "",
                    chunk["content"],
                    "",
                ])

            lines.extend([
                "#### Retrieved top 5",
                "",
            ])

            for rank, chunk in enumerate(
                analysis["top5_chunks"],
                start=1,
            ):

                status = (
                    "EXPECTED"
                    if chunk["is_expected"]
                    else "NON-ANNOTATED"
                )

                lines.extend([
                    (
                        f"**Rank {rank} — "
                        f"{chunk['title']} — {status}**"
                    ),
                    "",
                    f"Chunk ID: {chunk['chunk_id']}",
                    "",
                    f"Ranks: {chunk['ranks']}",
                    "",
                    f"Scores: {chunk['scores']}",
                    "",
                    chunk["content"],
                    "",
                ])

    output_path = (
        ROOT / "ranking_error_report_development.md"
    )

    output_path.write_text(
        "\n".join(lines),
        encoding="utf-8",
    )

    print(f"Report saved to {output_path}")



def test_ranking_error_analysis() -> None:

    results = evaluate_ranking_errors()

    rows = list(results.values())

    supported = [
        row for row in rows
        if row["coverage_status"] == "supported"
    ]

    partial = [
        row for row in rows
        if row["coverage_status"] == "partial"
    ]

    methods = ("rrf", "cross_encoder")

    groups = {
        "supported": supported,
        "partial": partial,
        "all_evaluable": rows,
    }

    summaries = {
        name: {
            method: summarize_ranking_errors(
                group,
                method,
            )
            for method in methods
        }
        for name, group in groups.items()
    }

    categories = sorted({
        row["category"] for row in supported
    })

    difficulties = sorted({
        row["difficulty"] for row in supported
    })

    by_category = {
        category: {
            method: summarize_ranking_errors(
                [
                    row for row in supported
                    if row["category"] == category
                ],
                method,
            )
            for method in methods
        }
        for category in categories
    }

    by_difficulty = {
        difficulty: {
            method: summarize_ranking_errors(
                [
                    row for row in supported
                    if row["difficulty"] == difficulty
                ],
                method,
            )
            for method in methods
        }
        for difficulty in difficulties
    }

    comparison = {
        key: sum(
            len(row["comparison"][key])
            for row in supported
        )
        for key in (
            "missed_by_both",
            "recovered_by_cross_encoder",
            "recovered_by_rrf",
        )
    }

    output = {
        "experiment": "ranking_error_analysis",

        "split": "development",

        "candidate_k": CANDIDATE_K,

        "top_k": TOP_K,

        "rrf_c": RRF_C,

        "summary": summaries,

        "comparison": comparison,

        "by_category": by_category,

        "by_difficulty": by_difficulty,

        "questions": results,
    }

    output_path = (
        ROOT
        / "benchmark_results_ranking_errors_development.json"
    )

    with output_path.open("w", encoding="utf-8") as f:

        json.dump(
            output,
            f,
            indent=2,
            ensure_ascii=False,
        )

    print("\nSUPPORTED QUESTIONS\n")

    print(
        json.dumps(
            summaries["supported"],
            indent=2,
        )
    )

    print("\nCOMPARISON\n")

    print(
        json.dumps(
            comparison,
            indent=2,
        )
    )

    print(f"\nResults saved to {output_path}")

    generate_ranking_error_report(results)



# ============================================================================
# 08 | Points d’entrée — exécution active et variantes historiques
# ============================================================================

if __name__ == "__main__":
    test_ranking_error_analysis()


# if __name__ == "__main__":
#     test_rrf_grid_benchmark()


# if __name__ == "__main__":
#     test_weighted_rrf_benchmark()

# if __name__ == "__main__":

#     #generate_cross_encoder_cache()

#     test_cross_encoder_depth_benchmark()

# if __name__ == "__main__":
#     test_cross_encoder_benchmark()


# if __name__ == "__main__":

#     test_rrf_benchmark()
            
   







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