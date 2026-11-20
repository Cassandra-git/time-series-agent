from pathlib import Path

from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_ollama import ChatOllama
import pymupdf
import base64
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
from pypdf import Document





DB_LOCATION = "./chroma_langchain_db"

embeddings = OllamaEmbeddings(
        model="mxbai-embed-large",
        base_url="http://172.20.128.1:11434"
    )

llm= ChatOllama(
    model = "qwen3:8b",
    base_url = "http://172.20.128.1:11434"
)





def describe_image(image_bytes: bytes, extension: str) -> str:
    encoded_image = base64.b64encode(image_bytes).decode("utf-8")

    mime_type = "image/jpeg" if extension.lower() in ("jpg", "jpeg") else "image/png"

    message = HumanMessage(
        content=[
            {
                "type": "text",
                "text": (
                    "Décris cette image technique issue d'un document "
                    "sur les moteurs d'avion. Identifie les composants, "
                    "les axes, les unités et les informations importantes. "
                    "N'invente aucune information illisible."
                )
            },
            {
                "type": "image_url",
                "image_url": f"data:{mime_type};base64,{encoded_image}"
            }
        ]
    )

    response = llm.invoke([message])
    return response.content


def extract_tables(pdf_path: str):
    tables = []

    with pymupdf.open(pdf_path) as pdf:
        for page_number, page in enumerate(pdf, start=1):
            for table in page.find_tables().tables:
                tables.append({
                    "page": page_number,
                    "data": table.extract()
                })

    return tables




def extract_images(pdf_path: str) -> list[dict]:
    images = []

    with pymupdf.open(pdf_path) as pdf:
        for page_number, page in enumerate(pdf, start=1):
            for image in page.get_images(full=True):
                xref = image[0]
                image_data = pdf.extract_image(xref)

                images.append({
                    "page": page_number,
                    "image_bytes": image_data["image"],
                    "extension": image_data["ext"]
                })

    return images

def load_pdf_file(file_path: str) -> list:
    """Charge le texte d'un fichier PDF."""

    loader = PyPDFLoader(file_path)
    return loader.load()


import re
import unicodedata

from pathlib import Path
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader




def clean_text(text: str) -> str:
    
    text = text.replace("\x00", "")
    text = text.replace("\u00a0", " ")

    
    text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)

    
    text = re.sub(r"(?<!\n)\n(?!\n)", " ", text)

    text = re.sub(r"\n{2,}", "\n\n", text)

    
    text = re.sub(r"[ \t]+", " ", text)

    return text.strip()




def load_pdf_file(file_path: str) -> list[Document]:
    documents = PyPDFLoader(file_path).load()

    for doc in documents:
        doc.page_content = clean_text(doc.page_content)
        doc.metadata["type"] = "text"

    return [doc for doc in documents if doc.page_content]




def format_table(table: dict, file_path: str) -> Document:
    rows = table["data"]

    lines = []

    for row in rows:
        cells = [
            str(cell).strip() if cell is not None else ""
            for cell in row
        ]

        lines.append(" | ".join(cells))

    return Document(
        page_content="\n".join(lines),
        metadata={
            "source": file_path,
            "page": table["page"] - 1,
            "type": "table"
        }
    )




def format_tables(file_path: str) -> list[Document]:
    tables = extract_tables(file_path)

    return [
        format_table(table, file_path)
        for table in tables
        if table["data"]
    ]




def format_images(file_path: str) -> list[Document]:
    images = extract_images(file_path)

    documents = []

    for image in images:
        description = describe_image(
            image["image_bytes"],
            image["extension"]
        )

        if not description.strip():
            continue

        documents.append(
            Document(
                page_content=clean_text(description),
                metadata={
                    "source": file_path,
                    "page": image["page"] - 1,
                    "type": "image"
                }
            )
        )

    return documents




def normalize_collection_name(file_name: str) -> str:
    name = Path(file_name).stem

    name = unicodedata.normalize("NFKD", name)
    name = name.encode("ascii", "ignore").decode("ascii")

    name = re.sub(r"[^a-zA-Z0-9._-]+", "_", name)
    name = name.strip("._-")

    if len(name) < 3:
        raise ValueError("Nom de collection trop court")

    if len(name) > 512:
        name = name[:512].rstrip("._-")

    return name




def prepare_documents(file_path: str) -> list[Document]:
    documents = load_pdf_file(file_path)

    documents.extend(format_tables(file_path))
    documents.extend(format_images(file_path))

    return documents


def create_embeddings(file_paths: list[str]) -> None:
    """cut and indexes texts in chroma"""

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )

    for file_path in file_paths:

        file_name = Path(file_path).stem

        print(f"\nChargement du PDF : {file_name}")

        documents = prepare_documents(file_path)
        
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
        collection_name=normalize_collection_name(file_name),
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
        f"Source : {doc.metadata.get('source', 'inconnue')}\n"
        f"Page : {doc.metadata.get('page', -1) + 1}\n"
        f"Type : {doc.metadata.get('type', 'text')}\n"
        f"Contenu :\n{doc.page_content}"
        for doc in documents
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





