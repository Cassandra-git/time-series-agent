from pathlib import Path

from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_ollama import ChatOllama

DB_LOCATION = "./chroma_langchain_db"

embeddings = OllamaEmbeddings(
        model="mxbai-embed-large",
        base_url="http://172.20.128.1:11434"
    )

llm= ChatOllama(
    model = "qwen3:8b",
    base_url = "http://172.20.128.1:11434"
)

def load_pdf_file(file_path: str) -> list:
    """Charge le texte d'un fichier PDF."""

    loader = PyPDFLoader(file_path)
    return loader.load()


def create_embeddings(file_paths: list[str]) -> None:
    """cut and indexes texts in chroma"""

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )

    for file_path in file_paths:

        file_name = Path(file_path).stem

        print(f"\nChargement du PDF : {file_name}")

        documents = load_pdf_file(file_path)
        chunks = splitter.split_documents(documents)

        print(f"Nombre de chunks : {len(chunks)}")

        vector_store = Chroma(
            collection_name=file_name,
            persist_directory="./chroma_langchain_db",
            embedding_function=embeddings
        )

        batch_size = 10

        for i in range(0, len(chunks), batch_size):

            batch = chunks[i:i + batch_size]

            print(
                f"Indexation : {i + 1}/{len(chunks)}"
            )

            vector_store.add_documents(batch)

        print(f"Indexation terminée : {file_name}")


def get_retriever(file_name: str):
    """gives back the document part concerned"""

    vector_store = Chroma(
        collection_name=file_name,
        persist_directory=DB_LOCATION,
        embedding_function=embeddings
    )

    return vector_store.as_retriever(
        search_kwargs={"k": 5}
    )



def answer_with_rag(question: str, file_name: str) -> str:
    """answer a question with pdf informations"""
   
    retriever = get_retriever(file_name)
    documents = retriever.invoke(question)

    if not documents:
        return "Aucun passage documentaire trouvé."

    
    context = "\n\n".join(
        doc.page_content for doc in documents
    )

    
    llm = ChatOllama(
        model="qwen2.5", 
        base_url="http://172.20.128.1:11434"
    )

    prompt = f"""
    Tu es un assistant spécialisé dans l'analyse de moteurs d'avion.

    Réponds à la question en utilisant les documents fournis.
    N'invente pas d'informations absentes des documents.
    Si les documents ne permettent pas de répondre, indique-le.

    Documents :
    {context}

    Question :
    {question}
    """

    response = llm.invoke(prompt)

    return response.content





