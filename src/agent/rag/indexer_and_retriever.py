from pathlib import Path

from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from rag.loader import load_data


def create_embeddings(file_paths: list[str]) -> None:
    """Découpe les documents, crée les embeddings et les stocke."""

    embeddings = OllamaEmbeddings(model="mxbai-embed-large")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )

    for file_path in file_paths:
        df = load_data(file_path)
        file_name = Path(file_path).stem

        documents = []

        # Transforme chaque ligne en document
        for i, row in df.iterrows():

            content = " | ".join(
                f"{column}: {value}"
                for column, value in row.items()
            )

            documents.append(
                Document(
                    page_content=content,
                    metadata={
                        "source": file_path,
                        "row": i
                    }
                )
            )

        # Découpe les documents en chunks
        chunks = splitter.split_documents(documents)

        # Crée une collection par fichier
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

