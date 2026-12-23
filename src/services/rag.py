"""C-MAPSS knowledge base: sensor metadata, indexing and retrieval.

Build the persistent Chroma index from Markdown fiches; retrieve candidates
with vector similarity and BM25, then fuse ranks using RRF. Return Documents
without invoking a conversational LLM. Legacy helpers are retained for tests.
"""

import hashlib
from pathlib import Path
import re
import json
import frontmatter
import chromadb
import numpy as np

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from rank_bm25 import BM25Okapi


from docling.document_converter import (
    DocumentConverter,
    PdfFormatOption
)
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import (
    PdfPipelineOptions,
    TableFormerMode
)
from functools import lru_cache
from collections.abc import Callable

from agent.config import Settings

settings = Settings.from_env()


embeddings = OllamaEmbeddings(
    model=settings.embedding_model,
    base_url=settings.ollama_host
)


NASA_2008 = (
    "Saxena et al. (2008). "
    "Damage Propagation Modeling for Aircraft Engine "
    "Run-to-Failure Simulation. Table 2. "
    "https://doi.org/10.1109/PHM.2008.4711414"
)

SENSORS = {
    "T2": {
        "definition": "Fan inlet total temperature",
        "description": "Température totale à l'entrée de la soufflante.",
        "component": "Fan",
        "location": "Fan inlet",
        "unit": "degR",
        "physical_principles": [
            "Total temperature"
        ],
        "physical_relationships": [],
        "sources": [NASA_2008]
    },

    "T24": {
        "definition": "Low pressure compressor outlet total temperature",
        "description": "Température totale en sortie du compresseur basse pression.",
        "component": "Low pressure compressor (LPC)",
        "location": "LPC outlet",
        "unit": "degR",
        "physical_principles": [
            "Total temperature",
            "Low pressure compression"
        ],
        "physical_relationships": [],
        "sources": [NASA_2008]
    },

    "T30": {
        "definition": "High pressure compressor outlet total temperature",
        "description": "Température totale en sortie du compresseur haute pression.",
        "component": "High pressure compressor (HPC)",
        "location": "HPC outlet",
        "unit": "degR",
        "physical_principles": [
            "Total temperature",
            "High pressure compression"
        ],
        "physical_relationships": [],
        "sources": [NASA_2008]
    },

    "T50": {
        "definition": "Low pressure turbine outlet total temperature",
        "description": "Température totale en sortie de la turbine basse pression.",
        "component": "Low pressure turbine (LPT)",
        "location": "LPT outlet",
        "unit": "degR",
        "physical_principles": [
            "Total temperature",
            "Low pressure turbine"
        ],
        "physical_relationships": [],
        "sources": [NASA_2008]
    },

    "P2": {
        "definition": "Fan inlet pressure",
        "description": "Pression à l'entrée de la soufflante.",
        "component": "Fan",
        "location": "Fan inlet",
        "unit": "psia",
        "physical_principles": [
            "Pressure"
        ],
        "physical_relationships": [],
        "sources": [NASA_2008]
    },

    "P15": {
        "definition": "Bypass duct total pressure",
        "description": "Pression totale dans le conduit secondaire.",
        "component": "Bypass duct",
        "location": "Bypass duct",
        "unit": "psia",
        "physical_principles": [
            "Total pressure",
            "Bypass airflow"
        ],
        "physical_relationships": [],
        "sources": [NASA_2008]
    },

    "P30": {
        "definition": "High pressure compressor outlet total pressure",
        "description": "Pression totale en sortie du compresseur haute pression.",
        "component": "High pressure compressor (HPC)",
        "location": "HPC outlet",
        "unit": "psia",
        "physical_principles": [
            "Total pressure",
            "High pressure compression"
        ],
        "physical_relationships": [],
        "sources": [NASA_2008]
    },

    "Nf": {
        "definition": "Actual fan rotational speed",
        "description": "Vitesse physique de rotation de la soufflante.",
        "component": "Fan",
        "location": None,
        "unit": "rpm",
        "physical_principles": [
            "Rotational speed"
        ],
        "physical_relationships": [],
        "sources": [NASA_2008]
    },

    "Nc": {
        "definition": "Actual core rotational speed",
        "description": "Vitesse physique de rotation du corps moteur.",
        "component": "Engine core",
        "location": None,
        "unit": "rpm",
        "physical_principles": [
            "Rotational speed"
        ],
        "physical_relationships": [],
        "sources": [NASA_2008]
    },

    "epr": {
        "definition": "Engine pressure ratio",
        "description": "Rapport entre les pressions P50 et P2.",
        "component": "Engine",
        "location": None,
        "unit": "dimensionless",
        "physical_principles": [
            "Pressure ratio"
        ],
        "physical_relationships": [
            "epr = P50 / P2"
        ],
        "sources": [NASA_2008]
    },

    "Ps30": {
        "definition": "High pressure compressor outlet static pressure",
        "description": "Pression statique en sortie du compresseur haute pression.",
        "component": "High pressure compressor (HPC)",
        "location": "HPC outlet",
        "unit": "psia",
        "physical_principles": [
            "Static pressure",
            "High pressure compression"
        ],
        "physical_relationships": [],
        "sources": [NASA_2008]
    },

    "Phi": {
        "definition": "Fuel flow divided by Ps30",
        "description": "Rapport du débit de carburant à la pression statique Ps30.",
        "component": None,
        "location": None,
        "unit": "pps/psi",
        "physical_principles": [
            "Fuel flow",
            "Static pressure"
        ],
        "physical_relationships": [
            "Phi = fuel_flow / Ps30"
        ],
        "sources": [NASA_2008]
    },

    "NRf": {
        "definition": "Corrected fan rotational speed",
        "description": "Vitesse corrigée de rotation de la soufflante.",
        "component": "Fan",
        "location": None,
        "unit": "rpm",
        "physical_principles": [
            "Corrected rotational speed"
        ],
        "physical_relationships": [],
        "sources": [NASA_2008]
    },

    "NRc": {
        "definition": "Corrected core rotational speed",
        "description": "Vitesse corrigée de rotation du corps moteur.",
        "component": "Engine core",
        "location": None,
        "unit": "rpm",
        "physical_principles": [
            "Corrected rotational speed"
        ],
        "physical_relationships": [],
        "sources": [NASA_2008]
    },

    "BPR": {
        "definition": "Bypass ratio",
        "description": "Taux de dilution.",
        "component": None,
        "location": None,
        "unit": "dimensionless",
        "physical_principles": [
            "Bypass ratio"
        ],
        "physical_relationships": [],
        "sources": [NASA_2008]
    },

    "farB": {
        "definition": "Combustor fuel-to-air ratio",
        "description": "Rapport carburant-air de la chambre de combustion.",
        "component": "Combustion chamber",
        "location": None,
        "unit": "dimensionless",
        "physical_principles": [
            "Fuel-air ratio",
            "Combustion"
        ],
        "physical_relationships": [],
        "sources": [NASA_2008]
    },

    "htBleed": {
        "definition": "Bleed air enthalpy",
        "description": "Enthalpie de soutirage.",
        "component": None,
        "location": None,
        "unit": None,
        "physical_principles": [
            "Enthalpy",
            "Bleed air"
        ],
        "physical_relationships": [],
        "sources": [NASA_2008]
    },

    "Nf_dmd": {
        "definition": "Fan rotational speed demand",
        "description": "Vitesse de rotation demandée de la soufflante.",
        "component": "Fan",
        "location": None,
        "unit": "rpm",
        "physical_principles": [
            "Rotational speed demand"
        ],
        "physical_relationships": [],
        "sources": [NASA_2008]
    },

    "PCNfR_dmd": {
        "definition": "Corrected fan rotational speed demand",
        "description": "Vitesse corrigée demandée de la soufflante.",
        "component": "Fan",
        "location": None,
        "unit": None,
        "physical_principles": [
            "Corrected rotational speed demand"
        ],
        "physical_relationships": [],
        "sources": [NASA_2008]
    },

    "W31": {
        "definition": "High pressure turbine cooling bleed flow",
        "description": "Débit de soutirage pour le refroidissement de la turbine haute pression.",
        "component": "High pressure turbine (HPT)",
        "location": None,
        "unit": "lbm/s",
        "physical_principles": [
            "Mass flow rate",
            "Turbine cooling",
            "Bleed air"
        ],
        "physical_relationships": [],
        "sources": [NASA_2008]
    },

    "W32": {
        "definition": "Low pressure turbine cooling bleed flow",
        "description": "Débit de soutirage pour le refroidissement de la turbine basse pression.",
        "component": "Low pressure turbine (LPT)",
        "location": None,
        "unit": "lbm/s",
        "physical_principles": [
            "Mass flow rate",
            "Turbine cooling",
            "Bleed air"
        ],
        "physical_relationships": [],
        "sources": [NASA_2008]
    }
}


# --- Optional historical PDF extraction ---

def create_pdf_converter() -> DocumentConverter:
    """Configure the optional legacy Docling PDF extractor; not used by Markdown indexing."""
    pipeline_options = PdfPipelineOptions()

    pipeline_options.artifacts_path = Path(settings.docling_artifacts_path)

    pipeline_options.do_ocr = False

    pipeline_options.do_table_structure = True
    pipeline_options.table_structure_options.mode = (
        TableFormerMode.ACCURATE
    )


    pipeline_options.do_formula_enrichment = False
    pipeline_options.do_code_enrichment = False

    pipeline_options.do_picture_description =  False

    pipeline_options.do_ocr = False
    pipeline_options.do_picture_classification = False

    return DocumentConverter(
        format_options={
            InputFormat.PDF: PdfFormatOption(
                pipeline_options=pipeline_options
            )
        }
    )


pdf_converter = None


def get_pdf_converter() -> DocumentConverter:
    """Reuse the optional PDF converter instead of rebuilding it for each file."""
    global pdf_converter

    if pdf_converter is None:
        pdf_converter = create_pdf_converter()

    return pdf_converter

def load_pdf_file(file_path: str) -> list[Document]:
    """Extract one Document per nonempty PDF page with zero-based page metadata (legacy)."""
    print("Début de la conversion Docling...", flush=True)
    result = get_pdf_converter().convert(file_path)
    print("Conversion Docling terminée.", flush=True)

    doc = result.document

    documents = []

    for page_number in sorted(doc.pages):

        content = doc.export_to_markdown(
            page_no=page_number
        )

        if content.strip():

            documents.append(
                Document(
                    page_content=content,
                    metadata={
                        "source": file_path,
                        "page": page_number - 1,
                        "type": "structured"
                    }
                )
            )

    return documents


# --- Vector store and collection maintenance ---

def get_vector_store():
    """Open the persistent Chroma collection shared by indexing and retrieval."""
    return Chroma(
        collection_name=settings.chroma_collection_name,
        persist_directory=settings.chroma_db_path,
        embedding_function=embeddings
    )


def clear_collection(confirm=False):
    """Delete only the configured RAG collection after explicit confirmation."""
    if not confirm:
        raise ValueError("Pass confirm=True to delete the collection.")
    client = chromadb.PersistentClient(path=settings.chroma_db_path)
    if settings.chroma_collection_name in [item.name for item in client.list_collections()]:
        client.delete_collection(settings.chroma_collection_name)
        build_bm25_index.cache_clear()
        print("Collection deleted:", settings.chroma_collection_name)
    else:
        print("Collection does not exist.")


def document_id(doc):
    """Compute the legacy content-and-metadata hash; active indexing uses path, rank and text."""
    text = f"{doc.metadata}|{doc.page_content}"
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def get_retriever(k: int = settings.rag_top_k):
    """Expose vector-only retrieval for baseline tests and debugging."""
    return get_vector_store().as_retriever(search_kwargs={"k": k})


# --- Documented sensor metadata access ---

def enrich_query(question: str) -> str:
    """Append known sensor definitions, locations and physical concepts without calling an LLM."""

    sensor_informations = []

    for sensor, metadata in SENSORS.items():
        pattern = rf"\b{re.escape(sensor)}\b"

        if re.search(pattern, question, flags=re.IGNORECASE):

            information = [
                f"{sensor}: {metadata['definition']}"
            ]

            if metadata["component"]:
                information.append(
                    f"Component: {metadata['component']}"
                )

            if metadata["location"]:
                information.append(
                    f"Location: {metadata['location']}"
                )

            if metadata["physical_principles"]:
                information.append(
                    "Physical concepts: "
                    + ", ".join(metadata["physical_principles"])
                )

            sensor_informations.append("; ".join(information))

    if not sensor_informations:
        return question

    return (
        f"{question}\n"
        "Physical context:\n"
        + "\n".join(sensor_informations)
    )

def normalize_sensor_name(name: str) -> str:
    """Normalize a sensor identifier for case-insensitive lookup."""
    return name.strip().casefold()


def get_sensor_definitions(sensors: list[str]) -> dict:
    """Return documented metadata for recognized sensor identifiers; omit unknown ones."""
    return_dict={}
    for sensor in sensors:
        for key in SENSORS:
            if normalize_sensor_name(sensor) == normalize_sensor_name(key):
                return_dict[key] = SENSORS[key]
                break

    return return_dict


# --- Markdown indexing ---

def load_markdown_file(file_path: str) -> list[Document]:
    """Load one fiche, preserve scalar front matter and exclude the trailing source section from searchable text."""
    documents = []
    metadata = {}
    content_lines = []

    with open(file_path, "r", encoding="utf-8") as file:
        post = frontmatter.load(file)

    lines = post.content.splitlines()

    for line in lines:

        if line.strip() in ("## Sources", "## Sources à contrôler"):
            break

        content_lines.append(line)

    cleaned_content = "\n".join(content_lines).strip()

    for key, value in post.metadata.items():

        if isinstance(value, (dict, list)):
            value = json.dumps(value, ensure_ascii=False)

        elif value is None:
            value = ""

        metadata[str(key)] = value

    metadata["source"] = str(file_path)
    metadata["type"] = "markdown"

    documents.append(
        Document(
            page_content=cleaned_content,
            metadata=metadata,
        )
    )

    return documents


def prepare_documents(file_path: str) -> list[Document]:
    """Load a Markdown fiche through the current indexing entry point."""
    return load_markdown_file(file_path)


def create_embeddings(
    folder_path: str = str(
        Path(settings.rag_documents_path) / "knowledge_base"
    )
) -> None:
    """Split fiches, prepend titles and index only missing stable chunk IDs in Chroma."""
    vector_store = get_vector_store()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.rag_chunk_size,
        chunk_overlap=settings.rag_chunk_overlap
    )

    folder = Path(folder_path)
    fiches_path = folder / "fiches"

    if not fiches_path.is_dir():
        raise FileNotFoundError(
            f"Répertoire introuvable : {fiches_path}"
        )

    files = sorted(fiches_path.rglob("*.md"))

    print(f"Nombre de fiches à traiter : {len(files)}")

    for file in files:

        print(f"\nIndexation : {file.name}", flush=True)

        print("Début de l'extraction...", flush=True)
        documents = prepare_documents(str(file))
        print("Extraction terminée.", flush=True)

        if not documents:
            print("Aucun contenu extrait.")
            continue

        print("Début du chunking...", flush=True)
        chunks = splitter.split_documents(documents)
        print("Chunking terminé.", flush=True)

        if not chunks:
            print("Aucun chunk généré.")
            continue

        relative_path = file.relative_to(folder).as_posix()

        for i, chunk in enumerate(chunks):

            title = chunk.metadata.get("title", file.stem)

            chunk.page_content = (
                f"Title: {title}\n\n"
                f"{chunk.page_content}"
            )

            chunk.metadata["chunk_index"] = i
            chunk.metadata["relative_path"] = relative_path

        ids = [
            hashlib.sha256(
                f"{relative_path}:{i}:{chunk.page_content}".encode("utf-8")
            ).hexdigest()
            for i, chunk in enumerate(chunks)
        ]

        existing_ids = set(
            vector_store.get(ids=ids, include=[])["ids"]
        )

        pending = [
            (chunk, chunk_id)
            for chunk, chunk_id in zip(chunks, ids)
            if chunk_id not in existing_ids
        ]

        print(f"Nombre de chunks : {len(chunks)}")
        print(f"Déjà indexés : {len(existing_ids)}")
        print(f"Restant à indexer : {len(pending)}")

        for i in range(0, len(pending), 10):

            batch = pending[i:i + 10]

            vector_store.add_documents(
                documents=[chunk for chunk, _ in batch],
                ids=[chunk_id for _, chunk_id in batch]
            )

            print(
                f"Progression : "
                f"{min(i + 10, len(pending))}/{len(pending)}"
            )

        print(f"Indexation terminée : {file.name}")

    # The lexical index must reflect all newly indexed chunks.
    build_bm25_index.cache_clear()


# --- BM25 lexical retrieval ---

def tokenize(text: str) -> list[str]:
    """Tokenize BM25 input while preserving known sensor identifiers."""
    lexical_list = []
    sensors = {sensor.lower() for sensor in SENSORS}

    words = text.lower().split()

    for word in words:
        word = word.strip(".,;:!?()[]{}\"'")

        normalized_word = word.replace("-", "_")

        if normalized_word in sensors:
            lexical_list.append(normalized_word)
        else:
            lexical_list.extend(
                re.sub(r"[-_.,;:!?()'’/]+", " ", word).split()
            )

    return lexical_list


@lru_cache(maxsize=1)
def build_bm25_index():
    """Cache BM25 and its aligned Chroma IDs, texts and metadata until reindexing."""

    data = get_vector_store().get(
        include=["documents", "metadatas"]
    )

    corpus = [
        tokenize(passage)
        for passage in data["documents"]
    ]

    if not corpus or not any(corpus):
        raise ValueError("The lexical corpus is empty.")

    bm25 = BM25Okapi(corpus)

    return bm25, data


def lexical_search(
    question: str,
    k: int,
    bm25,
    data
) -> list[tuple[Document, float, float]]:
    """Return up to k lexical Documents with BM25 score and query-token coverage."""

    passages_concerned = []

    if k <= 0:
        return passages_concerned

    query_tokens = tokenize(question)
    scores = bm25.get_scores(query_tokens)

    passages_indices_sorted = np.argsort(scores)[::-1]

    for p in passages_indices_sorted:

        coverage = lexical_coverage(query_tokens,bm25.doc_freqs[p])

        document = Document(
            id=data["ids"][p],
            page_content=data["documents"][p],
            metadata=data["metadatas"][p]
        )


        passages_concerned.append(
            (document, float(scores[p]), coverage)
        )

        if len(passages_concerned) == k:
            break

    return passages_concerned


def lexical_coverage(query_tokens: list[str], document_freqs: dict[str, int]) -> float:
    """Return the percentage of distinct query tokens present in a document."""
    set_q = set(query_tokens)
    set_doc_freq = set(document_freqs)

    if not set_q:
        return 0.0

    count = len(set_q & set_doc_freq)

    return (count / len(set_q)) * 100


# --- Historical hybrid baseline (benchmark only) ---

def hybrid_search(
    question: str,
    bm25,
    data
) -> list[Document]:
    """Legacy hybrid baseline: three vector candidates plus conditional lexical enrichment."""

    selected_documents = []
    selected_ids = set()
    lexical_count = 0

    # 1. Vector search
    vector_results = get_vector_store().similarity_search(
        question,
        k=3
    )

    # 2. Preserve the three vector passages
    for doc in vector_results:

        if doc.id is None:
            raise ValueError("Missing ChromaDB document ID.")

        if doc.id not in selected_ids:
            selected_documents.append(doc)
            selected_ids.add(doc.id)

    # 3. Lexical search
    lexical_results = lexical_search(
        question,
        k=5,
        bm25=bm25,
        data=data
    )

    # 4. Select lexical passages
    for doc, score, coverage in lexical_results:

        if doc.id is None:
            raise ValueError("Missing ChromaDB document ID.")

        # Exclude duplicate passages
        if doc.id in selected_ids:
            continue

        # Accept the first two unique lexical passages
        # Additional passages require coverage above 90%
        if lexical_count < 2 or coverage > 90.0:

            selected_documents.append(doc)
            selected_ids.add(doc.id)

            lexical_count += 1

    return selected_documents


# --- Production hybrid retrieval: vector + BM25 + RRF ---

def reciprocal_rank_fusion(vectors_ids: list[str],lexical_ids: list[str],c: int = 10) -> list[str]:
    """Fuse ranked chunk IDs by summing 1/(c + rank) across the two retrieval lists."""
    if c <= 0:
        raise ValueError("c must be strictly positive")

    scores: dict[str, float] = {}

    for ranked_ids in (vectors_ids, lexical_ids):
        for rank, chunk_id in enumerate(ranked_ids, start=1):
            scores[chunk_id] = (
                scores.get(chunk_id, 0.0)
                + 1 / (c + rank)
            )

    return sorted(
        scores,
        key=scores.__getitem__,
        reverse=True,
    )


def get_chunk_id(document: Document) -> str:
    """Return a Chroma chunk identifier or fail on an unidentifiable document."""
    if document.id is None:
        raise ValueError("Document has no chunk identifier")

    return document.id

CANDIDATE_K = 30
MAX_RAG_TOP_K = 5
RRF_C = 10


def retrieve_scientific_knowledge(question: str,top_k: int = 5) -> list[Document]:
    """Rank the union of 30 vector and 30 BM25 candidates by RRF (c=10); return at most five Documents."""
    question = question.strip()

    if not question:
        return []

    if top_k <= 0:
        raise ValueError("top_k must be strictly positive")

    top_k = min(top_k, MAX_RAG_TOP_K)

    # 1. Retrieve the lexical index and corpus
    bm25, data = build_bm25_index()

    # 2. Retrieve lexical candidates
    lexical_passages = lexical_search(
        question=question,
        k=CANDIDATE_K,
        bm25=bm25,
        data=data,
    )

    # 3. Retrieve vector candidates
    vectorial_passages = (
        get_vector_store()
        .similarity_search_with_score(
            question,
            k=CANDIDATE_K,
        )
    )

    # 4. Extract documents
    vectorial_docs = [
        doc for doc, _ in vectorial_passages
    ]

    lexical_docs = [
        doc for doc, _, _ in lexical_passages
    ]

    # 5. Extract ranked identifiers
    vectors_ids = [
        get_chunk_id(doc)
        for doc in vectorial_docs
    ]

    lexical_ids = [
        get_chunk_id(doc)
        for doc in lexical_docs
    ]

    # 6. Build the candidate union
    documents_by_id = {
        get_chunk_id(doc): doc
        for doc in vectorial_docs + lexical_docs
    }

    # 7. Rank candidates using RRF
    ranked_ids = reciprocal_rank_fusion(
        vectors_ids=vectors_ids,
        lexical_ids=lexical_ids,
        c=RRF_C,
    )

    # 8. Return the best five documents
    return [
        documents_by_id[chunk_id]
        for chunk_id in ranked_ids[:top_k]
    ]


# --- Legacy document/token-budget experiments (not used by AgentSession) ---

def deduplicate_documents(documents: list[Document]) -> list[Document]:
    """Keep the first occurrence of each chunk ID in a list of Documents."""
    unique_documents: dict[str, Document] = {}

    for document in documents:
        chunk_id = get_chunk_id(document)

        if chunk_id not in unique_documents:
            unique_documents[chunk_id] = document

    return list(unique_documents.values())


def format_scientific_context(documents: list[Document]) -> str:
    """Render full Documents for the older token-budget experiments; not used by the agent."""
    sections = []

    for document in documents:

        metadata = document.metadata

        chunk_id = get_chunk_id(document)
        title = metadata.get("title", "Unknown")
        path = metadata.get("relative_path", "Unknown")
        sources = metadata.get("sources", "Not available")

        section = (
            f"Chunk ID: {chunk_id}\n"
            f"Title: {title}\n"
            f"Document path: {path}\n"
            f"Sources: {sources}\n"
            f"Content:\n{document.page_content}"
        )

        sections.append(section)

    return "\n\n---\n\n".join(sections)


