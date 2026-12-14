"""PDF indexing and retrieval for the C-MAPSS project."""

import hashlib
from pathlib import Path
import re
import json
import frontmatter
import chromadb
import numpy as np

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings, ChatOllama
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




def create_pdf_converter() -> DocumentConverter:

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
    global pdf_converter

    if pdf_converter is None:
        pdf_converter = create_pdf_converter()

    return pdf_converter

def load_pdf_file(file_path: str) -> list[Document]:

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
    


# def prepare_documents(file_path: str) -> list[Document]:

#     return load_pdf_file(file_path)



def get_vector_store():
    """Open the same persistent Chroma collection for indexing and searching."""
    return Chroma(
        collection_name=settings.chroma_collection_name,
        persist_directory=settings.chroma_db_path,
        embedding_function=embeddings
    )


def clear_collection(confirm=False):
    """ Remove only the RAG collection, after explicit confirmation."""
    if not confirm:
        raise ValueError("Pass confirm=True to delete the collection.")
    client = chromadb.PersistentClient(path=settings.chroma_db_path)
    if settings.chroma_collection_name in [item.name for item in client.list_collections()]:
        client.delete_collection(settings.chroma_collection_name)
        print("Collection deleted:", settings.chroma_collection_name)
    else:
        print("Collection does not exist.")



def document_id(doc):
    """Make a repeatable ID so re-indexing does not create duplicate chunks."""
    text = f"{doc.metadata}|{doc.page_content}"
    return hashlib.sha256(text.encode("utf-8")).hexdigest()



# def create_embeddings(
#     folder_path: str = settings.rag_documents_path
# ) -> None:

#     vector_store = get_vector_store()

#     splitter = RecursiveCharacterTextSplitter(
#         chunk_size=settings.rag_chunk_size,
#         chunk_overlap=settings.rag_chunk_overlap
#     )

#     pdf_files = sorted(Path(folder_path).rglob("*.pdf"))

#     if not pdf_files:
#         print("Aucun PDF trouvé.")
#         return

#     for pdf_path in pdf_files:

#         print(f"\nIndexation : {pdf_path.name}", flush=True)

#         print("Début de l'extraction...", flush=True)
#         documents = load_pdf_file(str(pdf_path))
#         print("Extraction terminée.", flush=True)

#         if not documents:
#             print("Aucun contenu extrait.")
#             continue

#         print("Début du chunking...", flush=True)
#         chunks = splitter.split_documents(documents)
#         print("Chunking terminé.", flush=True)

#         if not chunks:
#             print("Aucun chunk généré.")
#             continue

        
#         relative_path = pdf_path.relative_to(
#             Path(folder_path)
#         ).as_posix()

#         ids = [
#             hashlib.sha256(
#                 f"{relative_path}:{i}:{chunk.page_content}".encode("utf-8")
#             ).hexdigest()
#             for i, chunk in enumerate(chunks)
#         ]

        
#         existing_ids = set(
#             vector_store.get(ids=ids, include=[])["ids"]
#         )

#         pending = [
#             (chunk, chunk_id)
#             for chunk, chunk_id in zip(chunks, ids)
#             if chunk_id not in existing_ids
#         ]

#         print(f"Nombre de chunks : {len(chunks)}")
#         print(f"Déjà indexés : {len(existing_ids)}")
#         print(f"Restant à indexer : {len(pending)}")

       
#         for i in range(0, len(pending), 10):

#             batch = pending[i:i + 10]

#             vector_store.add_documents(
#                 documents=[chunk for chunk, _ in batch],
#                 ids=[chunk_id for _, chunk_id in batch]
#             )

#             print(
#                 f"Progression : "
#                 f"{min(i + 10, len(pending))}/{len(pending)}"
#             )

#         print(f"Indexation terminée : {pdf_path.name}")


def enrich_query(question: str) -> str:
    """Enrich a question with documented C-MAPSS metadata."""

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

def get_retriever(k: int = settings.rag_top_k):
    """Return the five most similar chunks by default, without calling Qwen."""
    return get_vector_store().as_retriever(search_kwargs={"k": k})



# def test_retrieval(question, k=settings.rag_top_k):
#     """Print retrieved chunks and distances to evaluate retrieval without an LLM"""
#     results = get_vector_store().similarity_search_with_score(question, k=k)
#     for rank, (doc, distance) in enumerate(results, start=1):
#         source = Path(doc.metadata.get("source", "")).name
#         page = doc.metadata.get("page", 0) + 1
#         print(f"\n{rank}. {source} | page {page} | "
#               f"{doc.metadata.get('type')} | distance {distance:.4f}")
#         print(f"Chunk length: {len(doc.page_content)}")
#         print(doc.page_content)
#     return [doc for doc, _ in results]



def answer_with_rag(question, file_name=None):
    """Optionally generate a sourced explanation using Qwen and retrieved documents"""
    documents = get_retriever().invoke(question)
    if file_name:
        documents = [doc for doc in documents
                     if Path(doc.metadata.get("source", "")).name == Path(file_name).name]
    if not documents:
        return "Aucun passage documentaire trouvé."

    context = "\n\n".join(
        f"Source: {Path(doc.metadata['source']).name}, "
        f"page: {doc.metadata['page'] + 1}, type: {doc.metadata['type']}\n"
        f"{doc.page_content}"
        for doc in documents
    )
    prompt = (
        "Tu es un assistant spécialisé dans les moteurs turbofans et C-MAPSS. "
        "Utilise les documents fournis, cite leurs sources et pages, "
        "précise les hypothèses et ne confonds pas observation et causalité. "
        "Si les sources ne suffisent pas, dis-le.\n\n"
        f"Documents:\n{context}\n\nQuestion: {question}"
    )
    llm = ChatOllama(
    model=settings.ollama_model,
    base_url=settings.ollama_host
)
    return str(llm.invoke(prompt).content)

def normalize_sensor_name(name: str) -> str:
    return name.strip().casefold()


def get_sensor_definitions(sensors: list[str]) -> dict:
    return_dict={}
    for sensor in sensors:
        for key in SENSORS:
            if normalize_sensor_name(sensor) == normalize_sensor_name(key):
                return_dict[key] = SENSORS[key]
                break

    return return_dict


def rewrite_query(question: str) -> str:
    """Rewrite an enriched question into a technical search query."""

    llm = ChatOllama(
        model=settings.ollama_model,
        base_url=settings.ollama_host,
        temperature=0,
        reasoning=False,
        num_ctx=settings.num_ctx
    )

    prompt = f"""
You are a technical search query reformulation assistant
specialized in turbofan engines and C-MAPSS data.

Your task is to reformulate the provided question into a
precise scientific search query for a vector database.

Rules:
- Always write the search query in English.
- Replace sensor identifiers with their full physical definitions
  when these definitions are provided.
- Use relevant physical quantities, components and concepts
  from the provided metadata.
- Preserve the original meaning of the question.
- Do not invent sensor definitions or physical relationships.
- Do not introduce unsupported causal assumptions.
- Do not answer the question.
- Return only the reformulated search query.

Example:

Input:
What is the difference between P30 and Ps30?
Physical context:
P30: High pressure compressor outlet total pressure.
Ps30: High pressure compressor outlet static pressure.

Output:
Difference between total pressure and static pressure
at the high-pressure compressor outlet of a turbofan engine.

Question to reformulate:
{question}
"""

    response = llm.invoke(prompt)

    return response.content.strip()


def load_markdown_file(file_path: str) -> list[Document]:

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


def test_load_markdown_file(file_path: str):

    documents = load_markdown_file(file_path)

    print(f"Number of documents: {len(documents)}")

    for doc in documents:
        print("\n--- CONTENT ---")
        print(doc.page_content)

        print("\n--- METADATA ---")
        for key, value in doc.metadata.items():
            print(f"{key}: {value} | Type: {type(value).__name__}")


def prepare_documents(file_path: str) -> list[Document]:

    return load_markdown_file(file_path)


def create_embeddings(
    folder_path: str = str(
        Path(settings.rag_documents_path) / "knowledge_base"
    )
) -> None:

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


import re

def tokenize(text: str) -> list[str]:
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



import numpy as np
from rank_bm25 import BM25Okapi
from langchain_core.documents import Document


def build_bm25_index():
    """Build the lexical index from the ChromaDB corpus."""

    data = get_vector_store().get(
        include=["documents", "metadatas"]
    )

    corpus = []

    for passage in data["documents"]:
        corpus.append(tokenize(passage))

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
    """Retrieve the k most relevant lexical passages."""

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


def lexical_coverage(query_tokens: list[str],document_freqs: dict[str, int]) -> float:

    set_q = set(query_tokens)
    set_doc_freq = set(document_freqs)

    if not set_q:
        return 0.0

    count = len(set_q & set_doc_freq)

    return (count / len(set_q)) * 100


from langchain_core.documents import Document

from src.services.rag import get_vector_store
from src.services.lexical_retriever import lexical_search


def hybrid_search(
    question: str,
    bm25,
    data
) -> list[Document]:
    """Retrieve passages using vector search and conditional lexical enrichment."""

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