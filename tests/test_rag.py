# from src.services.rag import (
#     get_retriever,
#     answer_with_rag
# )

from langchain_chroma import Chroma
# from src.services.rag import embeddings, DB_LOCATION, COLLECTION_NAME
# from src.services.rag import create_embeddings

import logging

logging.basicConfig(level=logging.INFO)
logging.getLogger("docling").setLevel(logging.DEBUG)

# print("dans le fichier test_rag !!")
# print("début du remplissage d'un rag ? ")
# create_embeddings("src/rag_documents")
# print("fin du remplissage d'un rag ? ")

# vector_store = Chroma(
#     collection_name=COLLECTION_NAME,
#     persist_directory=DB_LOCATION,
#     embedding_function=embeddings
# )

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

# print("Nombre de passages indexés :", vector_store._collection.count())

# questions = [
#     "Comment les conditions de température et de pression à l'entrée du moteur influencent-elles la compression de l'air ?",


#     "Quels facteurs physiques peuvent expliquer une augmentation de T30 alors que T24 reste stable ?",


#     "Quelle est la différence entre P30 et Ps30 et quels phénomènes physiques expliquent cette différence ?",
  

#     "Comment la vitesse de rotation du fan influence-t-elle la pression du flux secondaire et le taux de dilution ?",
 

#     "Comment la turbine haute pression influence- t-elle le fonctionnement du compresseur haute pression ?",


#     "Comment les conditions d'entrée de la chambre de combustion et le rapport carburant/air influencent-ils les conditions thermiques en entrée de turbine ?",
  

#     "Comment le fonctionnement de la turbine basse pression influence-t-il la température des gaz en sortie, le fan et le compresseur basse pression ?",
   

#     "Comment les prélèvements d'air du compresseur destinés au refroidissement des turbines influencent-ils le fonctionnement du moteur ?",
   

#     "Quelle est la différence entre les vitesses physiques, corrigées et demandées du fan, et pourquoi peuvent-elles évoluer différemment ?",

  
#     "Une augmentation simultanée de T30, Nc et epr permet-elle d'identifier avec certitude le composant responsable de ces variations ?",

# ]

# retriever = get_retriever()

# for question in questions:

#     print(f"\n{'=' * 60}")
#     print(f"QUESTION : {question}")

#     documents = retriever.invoke(question)
#     print("type de document :", type(documents))

#     print(f"Nombre de passages : {len(documents)}")

#     for i, doc in enumerate(documents, start=1):
#         print(f"\n--- Passage {i} ---")

#         print("Source :", doc.metadata.get("source"))
#         page = doc.metadata.get("page")
#         print("Page :", page + 1 if page is not None else "inconnue")
#         print("Type :", doc.metadata.get("type", "text"))

#         texte = " ".join(doc.page_content.split())
#         print(texte[:1000])


# from services.rag import test_retrieval, enrich_query

# question = "Why does T30 increase while T24 remains stable?"

# print("\n--- TEST 1: Original query ---")
# test_retrieval(question)

# print("\n--- TEST 2: Enriched query ---")
# test_retrieval(enrich_query(question))

# print("\n--- TEST 3: Physical query ---")
# test_retrieval(
#     "Relationship between high pressure compressor inlet and "
#     "outlet total temperatures, compressor pressure ratio "
#     "and isentropic efficiency in a turbofan engine."
# )

# from services.rag import get_sensor_definitions
# from pprint import pprint

# pprint(get_sensor_definitions(["T30", "T24"]))
# pprint(get_sensor_definitions(["t30", " T24 "]))
# pprint(get_sensor_definitions(["T30", "T99"]))
# pprint(get_sensor_definitions([]))


from services.rag import enrich_query, test_retrieval

# questions = [
#     "L'air subit-il une accélération initiale avec une augmentation "
#     "progressive de sa vitesse en traversant le ventilateur ?",

#     "Comment fonctionne un turbofan ?",

#     "Comment l'air qui traverse le ventilateur est-il ensuite "
#     "divisé en deux flux ?",

#     "Quel problème engendre l'augmentation du taux de dérivation ?",

#     "Quelles sont les techniques de refroidissement "
#     "des aubages des turbines ?",

#     "What are the components of a turbofan?"
# ]

# for i, question in enumerate(questions, start=1):
#     print(f"\n{'=' * 80}")
#     print(f"QUESTION {i}: {question}")
#     print(f"{'=' * 80}")

#     test_retrieval(question)

# for question in questions:
#     print("\nOriginal question:", question)
#     print("Enriched question:", enrich_query(question))


# print("\n--- English query ---")

# test_retrieval(
#     "Film cooling and impingement cooling of "
#     "high-pressure gas turbine blades and vanes."
# )

# print("\n--- French query ---")

# test_retrieval(
#     "Refroidissement par film et par jets impactants "
#     "des aubes de rotor et de stator "
#     "des turbines à gaz haute pression."
# )



# from services.rag import get_vector_store
# import re


# def test_indexed_content(filename: str, keywords: list[str]):
#     """Inspect indexed chunks without performing similarity search."""

#     vector_store = get_vector_store()

#     data = vector_store.get(
#         include=["documents", "metadatas"]
#     )

#     total_chunks = 0
#     matching_chunks = 0

#     for chunk_id, content, metadata in zip(
#         data["ids"],
#         data["documents"],
#         data["metadatas"]
#     ):
#         source = metadata.get("source", "")
#         source_name = source.replace("\\", "/").split("/")[-1]

#         if source_name != filename:
#             continue

#         total_chunks += 1

#         # Normalize whitespace and case
#         normalized_content = re.sub(
#             r"\s+", " ", content
#         ).casefold()

#         matched_keywords = [
#             keyword
#             for keyword in keywords
#             if keyword.casefold() in normalized_content
#         ]

#         if matched_keywords:
#             matching_chunks += 1

#             print("\n" + "=" * 80)
#             print(f"Chunk ID: {chunk_id}")
#             print(f"Source: {source_name}")
#             print(f"Page: {metadata.get('page', 0) + 1}")
#             print(f"Chunk length: {len(content)}")
#             print(f"Matched keywords: {matched_keywords}")
#             print("-" * 80)
#             print(content)

#     print("\n" + "=" * 80)
#     print("SUMMARY")
#     print(f"Document: {filename}")
#     print(f"Total indexed chunks: {total_chunks}")
#     print(f"Matching chunks: {matching_chunks}")


# if __name__ == "__main__":
#     test_indexed_content(
#         filename="etude_thermodynamique_turboreacteur_un.pdf",
#         keywords=[
#             "incompatibility of spool speed",
#             "high-BPR",
#             "complex structure",
#             "development difficulty",
#             "substantially increasing costs"
#         ]
#     )

# questions = [
#     # Baseline
#     "Quel problème engendre l'augmentation du taux de dérivation ?",

#     # Précision du domaine
#     "Quels problèmes engendre l'augmentation du taux "
#     "de dérivation dans un moteur turbofan ?",

#     # Traduction anglaise
#     "What problems arise from increasing the bypass "
#     "ratio in a turbofan engine?",

#     # Vocabulaire technique
#     "Technical challenges associated with high bypass "
#     "ratio (BPR) turbofan engines."
# ]

# for question in questions:
#     print(f"\nQUESTION: {question}")
#     test_retrieval(question)






# Question : "Qu'est ce qu'un turbofan ?"
# Catégorie : 1 -> défintion de base 
# Domaine physique : tous

# Réponse attendue :



# Passage de référence 1 :
#     PDF :Turbofan-Engine_un
#     Page :1
#     Texte original :

# A turbofan is a type of aircraft engine consisting of a ducted fan which is 
# powered by a gas turbine. Part of the airstream from the ducted fan passes 
# through the gas turbine core, providing oxygen to burn fuel to create 
# power. However, most of the air flow bypasses the engine core, and is 
# accelerated by the fan blades in much the same manner as a propeller. 
# The combination of thrust produced from the fan and the exhaust from 
# the core is a more efficient process than other jet engine designs, resulting 
# in a comparatively low specific fuel consumption

# Passage de référence 2 (si nécessaire) :
#     PDF :Comment_fonctionne_un_turbofan_un
#     Page :1
#     Texte original :



# Le Turbofan doit son nom au grand ventilateur ou à la ventilation (traduction littérale) qui se trouve dans la
# l'actualité est située à l'avant du moteur.
# Ce qu'il fait essentiellement, c'est d'absorber une grande quantité d'air, de l'accélérer et de le
# expulsée par l'arrière à grande vitesse pour fournir la poussée à l'avion.
# Nous allons voir une photo pour mieux voir les parties et comment cela fonctionne



# Question : "Comment modélise-t-on une tendance sur les mesures de capteurs ?"
# Catégorie : 1 -> définition de base 
# Domaine physique : tous

# Réponse attendue :



# Passage de référence 1 :
#     PDF :RobustMonitoringofTurbofanSensors_deux
#     Page :2
#     Texte original :


# Sometime drifts are signatures of specific degradations of a 
# sensor,  but  for  some  other  measurements, it  may  r epresent 
# normal  effect  of  engine  wear,  normal  observation  (speeds) 
# or  even  consumption  (oil,  fuel).  The  abnormality  d iagnosis 
# must  be  able  to  deal  with  normal  trends.  The  trend  is 
# modeled  locally  w ith  a  linear  temporal  regression  on  a 
# buffer  of  past  observations.  The  regression  parameter  (the 
# trend)  is  computed  as  well  as  its  distribution  (the  trend 
# parameter  follows  a  student  distribution).  The  observed 
# trend is measured and compared to an interval of confidence 
# around the normal tendency.








# Question : "Comment refroidit-on les tuyères des turbines ?"
# Catégorie : 1 -> définition de base 
# Domaine physique : refroidissement

# Réponse attendue :



# Passage de référence 1 :
#     PDF :refoidissement_turbines_gaz
#     Page :2
#     Texte original :


# Les  tuyères  du  premier  étage  de  la  turbine  HPT  (High  Pressure   
# Turbine  )  (figure  2)  est  refroidie  par  jets  impactants  (§  1.2.4)  et  est   
# protégée  à  l’extérieur  par  plusieurs  étages  de  film  cooling.  À   
# l’intérieur de l’aubage sont situées deux tôles prismatiques trouées  
# qui  produisent  les  jets :  la  première  en  correspondance  du  bord  
# d’attaque (leading edge LE), la seconde dans la partie moyenne de  
# la tuyère. La partie terminale de la tuyère est refroidie par une série  
# de tubes axiaux qui émettent le FDR (fluide de refroidissement) sur  
# le bord de fuite (trailing edge TE) sur l’intrados (pressure side PS).  
# Les  trous  de  film  cooling  au  LE  sont  inclinés  vers  la  tête  de   
# l’aubage (extrémité libre de l’aubage ou sommet de l’aubage), tan-
# dis que les autres sont dans le sens de l’écoulement.






# Question : "Comment le turbofan de haut taux de dérivation maintient la vitesse de ses ventilateurs ?"
# Catégorie : 1 -> définition de base 
# Domaine physique : refroidissement

# Passage de référence 1 :
#     PDF :etude_thermodynamique_turboreavtuer_un
#     Page :2
#     Texte original :


# Given a significant increase in BPR, the turbofan must reduce its spool speed to maintain its fan tip
# speed as the radius increases for the same engine core. This, in turn, increases the number of stages for
# the LPC and LPT to maintain appropriate efficiencies and pressure ratios for these parts. In addition,
# reduced LP spool speed requires high torque of the LP shaft, and this will lead to big shaft diameters
# and increased core size. Furthermore, in order to run a bigger diameter fan, LP turbine diameter and
# its number of stages must increase [1,2,8,9]. In conclusion, the fan of high-BPR turbofans prefers low
# spool speed, but the LP turbine driving the fan prefers high spool speed. This contradiction is hard to
# solve, and we need a compromise to harmonize these two factors.



# Question : "Comment mesurer la poussée du turbofan et quels en sont les paramètres?"
# Catégorie : 1 -> définition de base 
# Domaine physique : refroidissement

# Passage de référence 1 :
#     PDF :relation_composants_turborécateur-10-28
#     Page :1
#     Texte original :
# Thrust is the force used to sustain the flight (thrust = drag), accelerated flight (thrust > 
# drag), deceleration (thrust < drag). Using figure 3.1 for the control volume, we can apply momentum 
# balance to the control volume. Uninstalled thrust F of a jet engine (single inlet and single exhaust) is 
# given by 
 
#  ( ) ( ) eoe
# c
# efuel APPg
# VmVmmF −+−+= 000 &&  (1a) 
 
# where fuelmm && ,0  are mass flow rates of inlet air and fuel respectively 
#  eo VV ,  are velocities at inlet and exit respectively 
#  eo PP ,  are pressure at inlet and exit respectively 




# Question : "Quels sont les matériaux utilisés dans un turbofan ?"
# Catégorie : 1 -> définition de base 
# Domaine physique : 

# Passage de référence 1 :
#     PDF :Turbofan-Engine-Technical-specifications_un
#     Page :2
#     Texte original : lignes d'un tableau à extraire


# Question : "Quels sont les conséquences du défaut d'un ventilateur sur le turbofan ?"
# Catégorie : 1 -> conceptuel
# Domaine physique : poussée 

# Passage de référence 1 :
#     PDF :
#     Page :
#     Texte original : 

questions = [
    
    "Qu'est ce qu'un turbofan ?",

    "Comment modélise-t-on une tendance sur les mesures de capteurs ?",

    
    "Comment refroidit-on les tuyères des turbines ?",

    "Comment le turbofan de haut taux de dérivation maintient la vitesse de ses ventilateurs ?",

    "Comment mesurer la poussée du turbofan et quels en sont les paramètres?",

    "Quels sont les matériaux utilisés dans un turbofan ?",

    "Quels sont les conséquences du défaut d'un ventilateur sur le turbofan ?",
]

for question in questions:
    print(f"\nQUESTION: {question}")
    test_retrieval(question)