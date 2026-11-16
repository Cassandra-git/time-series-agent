from pathlib import Path
import pandas as pd
import tabula

from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter



from langchain_community.document_loaders import PyPDFLoader


def load_pdf_file(file_path: str) -> list:
    """upload the text of a PDF file for the RAG."""

    loader = PyPDFLoader(file_path)

    return loader.load()


def create_embeddings(file_paths: list[str]) -> None:
    """Cut the doduments, create embeddings and store them"""

    embeddings = OllamaEmbeddings(model="mxbai-embed-large")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )

    for file_path in file_paths:

        file_name = Path(file_path).stem

        documents = load_pdf_file(file_name)
        chunks = splitter.split_documents(documents)

        
        vector_store = Chroma(
            collection_name=file_name,
            persist_directory="./chroma_langchain_db",
            embedding_function=embeddings
        )

        
        if chunks:
            vector_store.add_documents(chunks)

def get_retriever(file_name: str):
    embeddings = OllamaEmbeddings(model="mxbai-embed-large")

    vector_store = Chroma(
        collection_name=file_name,
        persist_directory="./chroma_langchain_db",
        embedding_function=embeddings
    )

    return vector_store.as_retriever(
        search_kwargs={"k": 5}
    )

