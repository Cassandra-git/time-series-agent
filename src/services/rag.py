"""PDF indexing and retrieval for the C-MAPSS project."""

import os
import hashlib
from pathlib import Path

import chromadb

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_text_splitters import RecursiveCharacterTextSplitter

from docling.document_converter import (
    DocumentConverter,
    PdfFormatOption
)
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import (
    PdfPipelineOptions,
    TableFormerMode
)

OLLAMA_HOST = os.getenv(
    "OLLAMA_HOST",
    "http://localhost:11434"
)

OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "qwen3:8b"
)

EMBEDDING_MODEL = os.getenv(
    "OLLAMA_EMBEDDING_MODEL",
    "mxbai-embed-large"
)

DB_LOCATION = os.getenv(
    "CHROMA_DB_PATH",
    "./chroma_langchain_db"
)

DOCUMENTS_PATH = os.getenv(
    "RAG_DOCUMENTS_PATH",
    "./src/rag_documents"
)

DOCLING_ARTIFACTS_PATH = Path(
    os.getenv(
        "DOCLING_ARTIFACTS_PATH",
        str(Path.home() / ".cache/docling/models")
    )
)


COLLECTION_NAME = "technical_documentation"

FORMULAS_FILE = "./formules_verifiees.json"

embeddings = OllamaEmbeddings(
    model=EMBEDDING_MODEL,
    base_url=OLLAMA_HOST
)


SENSORS = {
    "T2": "fan inlet total temperature; température totale entrée soufflante",
    "T24": "LPC outlet total temperature; température totale sortie compresseur basse pression",
    "T30": "HPC outlet total temperature; température totale sortie compresseur haute pression",
    "T50": "LPT outlet total temperature; température totale sortie turbine basse pression",
    "P2": "fan inlet pressure; pression entrée soufflante",
    "P15": "bypass duct total pressure; pression totale conduit secondaire",
    "P30": "HPC outlet total pressure; pression totale sortie compresseur haute pression",
    "Nf": "physical fan speed; vitesse physique soufflante",
    "Nc": "physical core speed; vitesse physique du corps moteur",
    "epr": "engine pressure ratio; rapport de pression moteur",
    "Ps30": "HPC outlet static pressure; pression statique sortie compresseur haute pression",
    "Phi": "fuel flow to Ps30 ratio; rapport débit carburant sur Ps30",
    "NRf": "corrected fan speed; vitesse corrigée soufflante",
    "NRc": "corrected core speed; vitesse corrigée corps moteur",
    "BPR": "bypass ratio; taux de dilution",
    "farB": "burner fuel-air ratio; rapport carburant-air",
    "htBleed": "bleed enthalpy; enthalpie de soutirage",
    "Nf_dmd": "demanded fan speed; vitesse demandée soufflante",
    "PCNfR_dmd": "demanded corrected fan speed; vitesse corrigée demandée soufflante",
    "W31": "HPT coolant bleed; débit de refroidissement turbine haute pression",
    "W32": "LPT coolant bleed; débit de refroidissement turbine basse pression",
}



def create_pdf_converter() -> DocumentConverter:

    pipeline_options = PdfPipelineOptions()

    pipeline_options.artifacts_path = DOCLING_ARTIFACTS_PATH

    pipeline_options.do_ocr = False

    pipeline_options.do_table_structure = True
    pipeline_options.table_structure_options.mode = (
        TableFormerMode.ACCURATE
    )

    #pipeline_options.do_formula_enrichment = True

    pipeline_options.do_formula_enrichment = False
    pipeline_options.do_code_enrichment = False

    pipeline_options.do_picture_description = False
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
    


def prepare_documents(file_path: str) -> list[Document]:

    return load_pdf_file(file_path)



def get_vector_store():
    """ Open the same persistent Chroma collection for indexing and searching."""
    return Chroma(collection_name=COLLECTION_NAME,
                  persist_directory=DB_LOCATION, embedding_function=embeddings)


def clear_collection(confirm=False):
    """ Remove only the RAG collection, after explicit confirmation."""
    if not confirm:
        raise ValueError("Pass confirm=True to delete the collection.")
    client = chromadb.PersistentClient(path=DB_LOCATION)
    if COLLECTION_NAME in [item.name for item in client.list_collections()]:
        client.delete_collection(COLLECTION_NAME)
        print("Collection deleted:", COLLECTION_NAME)
    else:
        print("Collection does not exist.")



def document_id(doc):
    """Make a repeatable ID so re-indexing does not create duplicate chunks."""
    text = f"{doc.metadata}|{doc.page_content}"
    return hashlib.sha256(text.encode("utf-8")).hexdigest()



def create_embeddings(folder_path: str = DOCUMENTS_PATH ) -> None:

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        persist_directory=DB_LOCATION,
        embedding_function=embeddings
    )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )

    pdf_files = sorted(Path(folder_path).rglob("*.pdf"))

    if not pdf_files:
        print("Aucun PDF trouvé.")
        return

    for pdf_path in pdf_files:

        print(f"\nIndexation : {pdf_path.name}", flush=True)

        print("Début de l'extraction...", flush=True)
        documents = load_pdf_file(str(pdf_path))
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

        
        relative_path = pdf_path.relative_to(
            Path(folder_path)
        ).as_posix()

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

        print(f"Indexation terminée : {pdf_path.name}")



def get_retriever(k=5):
    """Return the five most similar chunks by default, without calling Qwen."""
    return get_vector_store().as_retriever(search_kwargs={"k": k})



def test_retrieval(question, k=5):
    """Print retrieved chunks and distances to evaluate retrieval without an LLM"""
    results = get_vector_store().similarity_search_with_score(question, k=k)
    for rank, (doc, distance) in enumerate(results, start=1):
        source = Path(doc.metadata.get("source", "")).name
        page = doc.metadata.get("page", 0) + 1
        print(f"\n{rank}. {source} | page {page} | "
              f"{doc.metadata.get('type')} | distance {distance:.4f}")
        print(doc.page_content[:600])
    return [doc for doc, _ in results]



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
    model=OLLAMA_MODEL,
    base_url=OLLAMA_HOST
)
    return str(llm.invoke(prompt).content)


