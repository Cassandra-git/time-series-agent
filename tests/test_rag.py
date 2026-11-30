from src.services.rag import (
    get_retriever,
    answer_with_rag
)

from langchain_chroma import Chroma
from src.services.rag import embeddings, DB_LOCATION, COLLECTION_NAME
from src.services.rag import create_embeddings

import logging

logging.basicConfig(level=logging.INFO)
logging.getLogger("docling").setLevel(logging.DEBUG)

# print("dans le fichier test_rag !!")
# print("début du remplissage d'un rag ? ")
# create_embeddings("src/rag_documents")
# print("fin du remplissage d'un rag ? ")

vector_store = Chroma(
    collection_name=COLLECTION_NAME,
    persist_directory=DB_LOCATION,
    embedding_function=embeddings
)

import chromadb



# client = chromadb.PersistentClient(path=DB_LOCATION)

# collection = client.get_collection(COLLECTION_NAME)

# print("Avant suppression :", collection.count())

# #Supprime tous les enregistrements de cette collection.
# #La collection elle-même reste disponible.
# ids = collection.get(include=[])["ids"]

# for start in range(0, len(ids), 500):
#     collection.delete(ids=ids[start:start + 500])

# print("Après suppression :", collection.count())

print("Nombre de passages indexés :", vector_store._collection.count())

questions = [
    "Comment les conditions de température et de pression à l'entrée du moteur influencent-elles la compression de l'air ?",


    "Quels facteurs physiques peuvent expliquer une augmentation de T30 alors que T24 reste stable ?",


    "Quelle est la différence entre P30 et Ps30 et quels phénomènes physiques expliquent cette différence ?",
  

    "Comment la vitesse de rotation du fan influence-t-elle la pression du flux secondaire et le taux de dilution ?",
 

    "Comment la turbine haute pression influence- t-elle le fonctionnement du compresseur haute pression ?",


    "Comment les conditions d'entrée de la chambre de combustion et le rapport carburant/air influencent-ils les conditions thermiques en entrée de turbine ?",
  

    "Comment le fonctionnement de la turbine basse pression influence-t-il la température des gaz en sortie, le fan et le compresseur basse pression ?",
   

    "Comment les prélèvements d'air du compresseur destinés au refroidissement des turbines influencent-ils le fonctionnement du moteur ?",
   

    "Quelle est la différence entre les vitesses physiques, corrigées et demandées du fan, et pourquoi peuvent-elles évoluer différemment ?",

  
    "Une augmentation simultanée de T30, Nc et epr permet-elle d'identifier avec certitude le composant responsable de ces variations ?",

]

retriever = get_retriever()

for question in questions:

    print(f"\n{'=' * 60}")
    print(f"QUESTION : {question}")

    documents = retriever.invoke(question)

    print(f"Nombre de passages : {len(documents)}")

    for i, doc in enumerate(documents, start=1):
        print(f"\n--- Passage {i} ---")

        print("Source :", doc.metadata.get("source"))
        page = doc.metadata.get("page")
        print("Page :", page + 1 if page is not None else "inconnue")
        print("Type :", doc.metadata.get("type", "text"))

        texte = " ".join(doc.page_content.split())
        print(texte[:1000])