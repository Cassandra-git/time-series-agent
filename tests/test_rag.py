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

# questions = [
    
#     "Qu'est ce qu'un turbofan ?",

#     "Comment modélise-t-on une tendance sur les mesures de capteurs ?",

    
#     "Comment refroidit-on les tuyères des turbines ?",

#     "Comment le turbofan de haut taux de dérivation maintient la vitesse de ses ventilateurs ?",

#     "Comment mesurer la poussée du turbofan et quels en sont les paramètres?",

#     "Quels sont les matériaux utilisés dans un turbofan ?",

#     "Quels sont les conséquences du défaut d'un ventilateur sur le turbofan ?",
# ]

# for question in questions:
#     print(f"\nQUESTION: {question}")
#     test_retrieval(question)


from pathlib import Path
from collections import Counter

from services.rag import (
    load_markdown_file,
    create_embeddings,
    get_vector_store,
    settings,
    tokenize,
    build_bm25_index,
    lexical_search,
    hybrid_search,
    enrich_query
)

import frontmatter
def test_load_markdown_file():

    print("\n========== TEST MARKDOWN LOADING ==========")

    folder = (
        Path(settings.rag_documents_path)
        / "knowledge_base"
        / "fiches"
    )

    files = sorted(folder.rglob("*.md"))

    assert files, "Aucune fiche Markdown trouvée."

    print(f"Nombre de fiches trouvées : {len(files)}")

    file = files[0]

    print(f"Fiche testée : {file.name}")

    print("Chemin absolu :", file.resolve())

    post = frontmatter.load(str(file))

    print("Frontmatter détecté :", post.metadata)
    print("Début du contenu :", repr(post.content[:300]))

    documents = load_markdown_file(str(file))

    assert len(documents) == 1

    for doc in documents:

        assert doc.page_content.strip()

        print("\n--- CONTENT ---")
        print(doc.page_content)

        print("\n--- METADATA ---")

        for key, value in doc.metadata.items():

            print(
                f"{key}: {value} "
                f"| Type: {type(value).__name__}"
            )
            print("Metadata:", doc.metadata)


            assert isinstance(value, (str, int, float, bool))

        assert "source" in doc.metadata
        assert "title" in doc.metadata

    print("\nTest réussi.")


def test_create_embeddings():

    print("\n========== TEST INDEXATION ==========")

    vector_store = get_vector_store()

    before = len(vector_store.get(include=[])["ids"])

    create_embeddings()

    after = len(vector_store.get(include=[])["ids"])

    print(f"\nChunks avant indexation : {before}")
    print(f"Chunks après indexation : {after}")
    print(f"Nouveaux chunks : {after - before}")

    assert after > 0

    print("\nTest réussi.")


def test_indexed_content():

    print("\n========== TEST INDEXED CONTENT ==========")

    vector_store = get_vector_store()

    result = vector_store.get(
        include=["documents", "metadatas"]
    )

    ids = result["ids"]
    documents = result["documents"]
    metadatas = result["metadatas"]

    assert ids, "La collection est vide."

    print(f"Nombre total de chunks : {len(ids)}")

    sources = Counter(
        metadata["relative_path"]
        for metadata in metadatas
    )

    print(f"Nombre de fiches indexées : {len(sources)}")

    print("\n--- DISTRIBUTION DES CHUNKS ---")

    for source, count in sorted(sources.items()):
        print(f"{source} : {count} chunks")

    print("\n--- EXEMPLES DE CHUNKS ---")

    for chunk_id, content, metadata in list(
        zip(ids, documents, metadatas)
    )[:5]:

        print("\n" + "=" * 70)

        print(f"ID : {chunk_id}")
        print(f"Source : {metadata.get('source')}")
        print(f"Titre : {metadata.get('title')}")
        print(f"Chunk index : {metadata.get('chunk_index')}")
        print(f"Longueur : {len(content)} caractères")

        print("\nContenu :")
        print(content)

    print("\n--- VALIDATION DU CONTENU ---")

    for content, metadata in zip(documents, metadatas):

        assert content.strip()
        assert metadata["type"] == "markdown"

        print("Metadata:", metadata)
        print("Source:", metadata.get("source"))
        print("Title:", metadata.get("title"))

       
        assert "title" in metadata
        assert "source" in metadata
        assert "relative_path" in metadata
        assert "chunk_index" in metadata

        assert content.startswith(
            f"Title: {metadata['title']}\n\n"
        )

    folder = (
        Path(settings.rag_documents_path)
        / "knowledge_base"
    )

    expected_sources = {
        file.relative_to(folder).as_posix()
        for file in (folder / "fiches").rglob("*.md")
    }

    missing_sources = expected_sources - set(sources)
    unexpected_sources = set(sources) - expected_sources

    print(f"Fiches attendues : {len(expected_sources)}")
    print(f"Fiches indexées : {len(sources)}")
    print(f"Fiches manquantes : {missing_sources}")
    print(f"Fiches inattendues : {unexpected_sources}")

    assert not missing_sources
    assert not unexpected_sources

    print("\nTest réussi.")


def test_indexation_idempotence():

    print("\n========== TEST IDEMPOTENCE ==========")

    vector_store = get_vector_store()

    before = set(vector_store.get(include=[])["ids"])

    create_embeddings()

    after = set(vector_store.get(include=[])["ids"])

    assert before, "La collection initiale est vide."

    print(f"Chunks avant : {len(before)}")
    print(f"Chunks après : {len(after)}")
    print(f"Nouveaux chunks : {len(after - before)}")

    assert before == after, "L'indexation n'est pas idempotente."

    print("\nTest réussi.")


# def test_retrieval(question, k=settings.rag_top_k):
#     """Evaluate knowledge base retrieval without an LLM."""

#     print("\n" + "=" * 80)
#     print(f"Question : {question}")
#     print(f"Top K : {k}")
#     print("=" * 80)

#     results = get_vector_store().similarity_search_with_score(
#         question, k=k
#     )

#     for rank, (doc, distance) in enumerate(results, start=1):

#         metadata = doc.metadata

#         print("\n" + "-" * 80)
#         print(f"Rank : {rank}")
#         print(f"Distance : {distance:.4f}")
#         print(f"Fiche ID : {metadata.get('id', 'N/A')}")
#         print(f"Title : {metadata.get('title', 'N/A')}")
#         print(f"Source : {metadata.get('relative_path', 'N/A')}")
#         print(f"Type : {metadata.get('type', 'N/A')}")
#         print(f"Chunk index : {metadata.get('chunk_index', 'N/A')}")
#         print(f"Sources : {metadata.get('sources', 'N/A')}")
#         print(f"Chunk length : {len(doc.page_content)}")

#         print("\n--- CONTENT ---")
#         print(doc.page_content)

#     return [doc for doc, _ in results]


# def test_retrieval_baseline():

#     questions = [
#         "Qu'est-ce qu'un turbofan ?",

#         "Comment modélise-t-on une tendance sur les mesures de capteurs ?",

#         "Comment refroidit-on les tuyères des turbines ?",

#         "Comment le turbofan de haut taux de dérivation maintient "
#         "la vitesse de ses ventilateurs ?",

#         "Comment mesurer la poussée du turbofan et quels en sont "
#         "les paramètres ?",


#         "Quels sont les conséquences du défaut d'un ventilateur "
#         "sur le turbofan ?"
#     ]

#     for question in questions:
#         test_retrieval(question,  k=settings.rag_top_k)


# if __name__ == "__main__":
#     test_retrieval_baseline()


# if __name__ == "__main__":

    
#     test_load_markdown_file()
#     test_create_embeddings()
#     test_indexed_content()
#     test_indexation_idempotence()


# if __name__ == "__main__":

    # print(f"Collection : {settings.chroma_collection_name}")

    # assert len(get_vector_store().get(include=[])["ids"]) == 0

    # test_create_embeddings()
    # test_indexed_content()
    # test_retrieval_baseline()

# assert tokenize("Nf-dmd") == ["nf_dmd"]

# assert tokenize("Nf_dmd") == ["nf_dmd"]

# assert tokenize("PCNfR-dmd,") == ["pcnfr_dmd"]

# assert tokenize("High-pressure turbine") == [
#     "high", "pressure", "turbine"
# ]

# assert tokenize("Compare Nf-dmd and Nf_dmd.") == [
#     "compare", "nf_dmd", "and", "nf_dmd"
# ]

# assert tokenize("Nf_dmd") == ["nf_dmd"]

# assert tokenize("PCNfR-dmd,") == ["pcnfr_dmd"]

# assert tokenize("High-pressure turbine") == [
#     "high", "pressure", "turbine"
# ]

# assert tokenize("Compare Nf-dmd and Nf_dmd.") == [
#     "compare", "nf_dmd", "and", "nf_dmd"
# ]

# assert tokenize("") == []
# if __name__ == "__main__":
#     print(tokenize("Nf-dmd"))
#     print(tokenize("Nf_dmd"))
#     print(tokenize("High-pressure turbine"))
#     print(tokenize("Compare Nf-dmd and Ps30."))


# if __name__ == "__main__":

#     bm25, data = build_bm25_index()

#     print(f"Number of indexed passages: {bm25.corpus_size}")

#     questions = [
#     # "Comment refroidit-on les tuyères des turbines ?",
#     "How are turbine nozzle guide vanes cooled?"
#     ]
#     for question in questions:
#         results = lexical_search(question, 5, bm25, data)

#         for rank, (doc, score, coverage) in enumerate(results, start=1):
#             print("\n" + "-" * 80)
#             print(f"Rank: {rank}")
#             print(f"BM25 score: {score:.4f}")
#             print(f"coverage score: {coverage:.4f}")
#             print(f"Fiche ID: {doc.metadata.get('id')}")
#             print(f"Chroma ID: {doc.id}")
#             print(f"Content: {doc.page_content}")


#     question = "How are turbine nozzle guide vanes cooled?"
#     print("------------------------test recherche vectorielle--------------------")
#     test_retrieval(question, k=5)


import json



def export_benchmark_corpus():
    """Export indexed passages for manual relevance annotation."""

    data = get_vector_store().get(
        include=["documents", "metadatas"]
    )

    corpus = []

    for i, chunk_id in enumerate(data["ids"]):

        metadata = data["metadatas"][i]

        corpus.append({
            "chunk_id": chunk_id,
            "fiche_id": metadata.get("id"),
            "title": metadata.get("title"),
            "chunk_index": metadata.get("chunk_index"),
            "content": data["documents"][i]
        })

    corpus.sort(
        key=lambda doc: (
            doc["fiche_id"] or "",
            doc["chunk_index"] or 0
        )
    )

    with open(
        "benchmark_corpus.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            corpus,
            file,
            ensure_ascii=False,
            indent=4
        )

    print(f"Number of exported passages: {len(corpus)}")
    print("Corpus exported to benchmark_corpus.json")




def test_hybrid_benchmark():
    """Compare vector, lexical and hybrid retrieval performances."""

    benchmark = [
        (
            "How are turbine nozzle guide vanes cooled?",
            "COOL"
        ),
        (
            "How does a gearbox allow the fan and low-pressure "
            "turbine to rotate at different speeds?",
            "REL-FAN"
        ),
        (
            "How can sensor measurement trends be modeled "
            "using local regression?",
            "STAT-TREND"
        ),
        (
            "How does a fuel flow change affect turbine torque "
            "and spool speed during transients?",
            "REL-DYN-TORQUE"
        ),
        (
            "How does high angle of attack affect fan performance "
            "and compressor stability margins?",
            "REL-DYN-FAN"
        ),
        (
            "What is the relationship between fuel flow and "
            "compressor discharge pressure during throttle transients?",
            "REL-DYN-THROTTLE"
        )
    ]

    # Initialize retrieval systems
    bm25, data = build_bm25_index()
    vector_store = get_vector_store()

    methods = ["vector", "lexical", "hybrid"]

    metrics = {
        method: {
            "hits_at_1": 0,
            "hits_at_3": 0,
            "hits_at_5": 0,
            "hits_final": 0,
            "reciprocal_rank": 0.0,
            "total_passages": 0
        }
        for method in methods
    }

    def get_expected_rank(documents, expected_id):
        """Return the rank of the expected passage."""

        for rank, doc in enumerate(documents, start=1):
            if doc.metadata.get("id") == expected_id:
                return rank

        return None

    for question_number, (question, expected_id) in enumerate(
        benchmark, start=1
    ):

        print("\n" + "=" * 90)
        print(f"Question {question_number}: {question}")
        print(f"Expected fiche: {expected_id}")
        print("=" * 90)

        # 1. Vector retrieval
        vector_results = vector_store.similarity_search(
            question,
            k=30
        )

        # 2. Lexical retrieval
        lexical_results = lexical_search(
            question,
            k=5,
            bm25=bm25,
            data=data
        )

        lexical_documents = [
            doc for doc, score, coverage in lexical_results
        ]

        # 3. Hybrid retrieval
        hybrid_results = hybrid_search(
            question,
            bm25,
            data
        )

        results = {
            "vector": vector_results,
            "lexical": lexical_documents,
            "hybrid": hybrid_results
        }

        ranks = {}

        # 4. Evaluate each retrieval method
        for method, documents in results.items():

            rank = get_expected_rank(
                documents,
                expected_id
            )

            ranks[method] = rank

            metrics[method]["total_passages"] += len(documents)

            if rank is not None:

                metrics[method]["hits_final"] += 1

                if rank <= 1:
                    metrics[method]["hits_at_1"] += 1

                if rank <= 3:
                    metrics[method]["hits_at_3"] += 1

                if rank <= 5:
                    metrics[method]["hits_at_5"] += 1

                    metrics[method]["reciprocal_rank"] += (
                        1.0 / rank
                    )

            print(f"\n--- {method.upper()} SEARCH ---")
            print(f"Number of passages: {len(documents)}")
            print(f"Expected fiche rank: {rank}")

            for position, doc in enumerate(documents, start=1):

                fiche_id = doc.metadata.get("id")

                marker = (
                    " <-- EXPECTED"
                    if fiche_id == expected_id
                    else ""
                )

                print(f"{position}. {fiche_id}{marker}")

        # 5. Display lexical scores and coverage
        print("\n--- LEXICAL SCORES ---")

        for rank, (doc, score, coverage) in enumerate(
            lexical_results, start=1
        ):

            print(
                f"{rank}. {doc.metadata.get('id')} | "
                f"BM25: {score:.4f} | "
                f"Coverage: {coverage:.2f}%"
            )

        # 6. Compare hybrid and vector retrieval at k=5
        vector_rank = ranks["vector"]
        hybrid_rank = ranks["hybrid"]

        vector_hit = (
            vector_rank is not None and vector_rank <= 5
        )

        hybrid_hit = (
            hybrid_rank is not None and hybrid_rank <= 5
        )

        print("\n--- HYBRID IMPACT ---")

        if hybrid_hit and not vector_hit:
            print("GAIN: expected passage recovered.")

        elif vector_hit and not hybrid_hit:
            print("LOSS: expected passage removed from top 5.")

        elif vector_hit and hybrid_hit:

            if hybrid_rank < vector_rank:
                print("IMPROVEMENT: better ranking.")

            elif hybrid_rank > vector_rank:
                print("DEGRADATION: lower ranking.")

            else:
                print("UNCHANGED: same ranking.")

        else:
            print("FAILURE: expected passage absent from both top 5.")

        # 7. Validate hybrid retrieval constraints
        hybrid_ids = [doc.id for doc in hybrid_results]

        assert all(doc_id is not None for doc_id in hybrid_ids)
        assert len(hybrid_ids) == len(set(hybrid_ids))
        assert len(hybrid_results) <= 8

    # 8. Display global benchmark results
    n_questions = len(benchmark)

    print("\n" + "=" * 90)
    print("GLOBAL BENCHMARK RESULTS")
    print(f"Number of questions: {n_questions}")
    print("=" * 90)

    print(
        f"{'Method':<12}"
        f"{'Recall@1':>12}"
        f"{'Recall@3':>12}"
        f"{'Recall@5':>12}"
        f"{'Recall final':>15}"
        f"{'MRR@5':>10}"
        f"{'Avg docs':>12}"
    )

    print("-" * 85)

    for method, values in metrics.items():

        recall_at_1 = values["hits_at_1"] / n_questions
        recall_at_3 = values["hits_at_3"] / n_questions
        recall_at_5 = values["hits_at_5"] / n_questions
        recall_final = values["hits_final"] / n_questions

        mrr_at_5 = (
            values["reciprocal_rank"] / n_questions
        )

        avg_documents = (
            values["total_passages"] / n_questions
        )

        print(
            f"{method:<12}"
            f"{recall_at_1:>12.2%}"
            f"{recall_at_3:>12.2%}"
            f"{recall_at_5:>12.2%}"
            f"{recall_final:>15.2%}"
            f"{mrr_at_5:>10.4f}"
            f"{avg_documents:>12.2f}"
        )

    print("\nHybrid benchmark completed successfully.")


# if __name__ == "__main__":

    # export_benchmark_corpus()
    # test_hybrid_benchmark()
    # bm25, data = build_bm25_index()

    # question = "How does a gearbox allow the fan and low-pressure turbine to rotate at different speeds?" 

    # results = hybrid_search(question, bm25, data)

    # print(f"Question: {question}")
    # print(f"Number of selected passages: {len(results)}")

    # for rank, doc in enumerate(results, start=1):

    #     print("\n" + "-" * 80)
    #     print(f"Rank: {rank}")
    #     print(f"Fiche ID: {doc.metadata.get('id')}")
    #     print(f"Chroma ID: {doc.id}")
    #     print(f"Content: {doc.page_content}")

    # # Verify absence of duplicate passages
    # ids = [doc.id for doc in results]

    # assert len(ids) == len(set(ids))
    # assert len(results) <= 8

    # print("\nHybrid retrieval tests passed.")

def export_indexed_chunks():

    vector_store = get_vector_store()

    data = vector_store.get(
        include=["documents", "metadatas"]
    )

    chunks = []

    for chunk_id, content, metadata in zip(
        data["ids"],
        data["documents"],
        data["metadatas"],
        strict=True,
    ):
        chunks.append({
            "chunk_id": chunk_id,
            "content": content,
            "metadata": metadata,
        })

    output_path = Path("outputs/indexed_chunks.json")

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(
            chunks,
            file,
            ensure_ascii=False,
            indent=4,
        )

    print(f"Nombre de chunks exportés : {len(chunks)}")
    print(f"Fichier créé : {output_path.resolve()}")



# if __name__ == "__main__":

#     export_indexed_chunks()

from tools.rag_tool import provide_passages


def test_provide_passages():

    passages = provide_passages(
        "What physical relationships exist between Nc and T30?"
    )

    assert 0 < len(passages) <= 5

    chunk_ids = [
        passage["chunk_id"]
        for passage in passages
    ]

    assert all(chunk_ids)

    assert len(chunk_ids) == len(set(chunk_ids))

    for passage in passages:
        assert passage["content"].strip()

        print("\n" + "=" * 70)
        print("Rank:", passage["rank"])
        print("Title:", passage["title"])
        print("Sources:", passage["sources"])
        print("Content:", passage["content"])


def test_rag_top_k_limit():

    passages = provide_passages(
        question="What does T30 measure?",
        top_k=30,
    )

    assert len(passages) <= 5


def test_empty_question():

    assert provide_passages("   ") == []


from tools.rag_tool import provide_passages

questions = [
    (
        "What is the relationship between T24 "
        "and T30 in aircraft engines?"
    ),
    (
        "Relationship between low-pressure compressor "
        "outlet total temperature T24 and high-pressure "
        "compressor outlet total temperature T30."
    ),
    (
        "High-pressure compressor inlet and outlet total "
        "temperature relationship, compression work, "
        "pressure ratio and isentropic efficiency."
    ),
]

for question in questions:

    print("\nQUESTION:", question)

    passages = provide_passages(question)

    for rank, passage in enumerate(passages, start=1):

        print("\nRank:", rank)
        print("Source:", passage.get("source"))
        print("Title:", passage.get("title"))
        print("Content:", passage.get("content"))

def test_rag_prompt_comparison():

    import json
    from time import perf_counter

    from langchain_core.messages import (
        SystemMessage,
        HumanMessage,
    )

    from agent.config import Settings
    from agent.builder import build_model
    from tools.rag_tool import provide_passages

    settings = Settings.from_env()
    model = build_model(settings)

    question = (
        "Explain the physical relationship between T24 and T30 "
        "in C-MAPSS, including the relevant physical principles, "
        "equations and limitations."
    )

    retrieval_query = (
        "High-pressure compressor inlet and outlet total "
        "temperature relationship, compression work, "
        "pressure ratio and isentropic efficiency."
    )

    # Retrieve passages once for both experiments.
    passages = provide_passages(retrieval_query)

    assert len(passages) == 5

    documents = json.dumps(
        passages,
        ensure_ascii=False,
    )

    prompt_a = """
    You are a scientific engineering assistant.

    Answer the question using the provided documentation.

    Explain relevant physical principles, equations,
    assumptions and limitations.

    Cite the fiche identifiers supporting your explanation.

    Ignore irrelevant documentation.

    Never invent scientific references.
    """

    prompt_b = prompt_a + """

    Examine each retrieved passage independently.

    Determine which information directly addresses
    the user's question.

    Do not use a passage merely because it mentions
    one of the requested sensors.

    Ensure that the physical relationship described
    corresponds to the relationship being studied.

    Extract relevant facts, physical principles,
    equations, assumptions and limitations.

    A passage may contain both relevant and irrelevant
    information. Extract only the relevant information.

    Combine complementary information from all
    relevant passages.

    Preserve relevant mathematical equations and
    explain their variables.

    Cite the fiche identifiers associated with each
    documented explanation.

    Do not omit relevant scientific information merely
    to shorten the answer.

    If documentation is insufficient, explicitly
    identify the unsupported information.
    """

    configurations = {
        "PROMPT_A_BASELINE": prompt_a,
        "PROMPT_B_IMPROVED": prompt_b,
    }

    print("\n--- RETRIEVED PASSAGES ---")

    for rank, passage in enumerate(passages, start=1):

        print(
            f"Rank {rank}: "
            f"{passage.get('fiche_id')} | "
            f"{passage.get('title')}"
        )

    print("\nDocumentation characters:", len(documents))

    for name, prompt in configurations.items():

        print("\n" + "=" * 80)
        print("CONFIGURATION:", name)
        print("=" * 80)

        messages = [
            SystemMessage(content=prompt),

            HumanMessage(
                content=(
                    f"Question:\n{question}\n\n"
                    f"Scientific documentation:\n{documents}"
                )
            ),
        ]

        start = perf_counter()

        response = model.invoke(messages)

        latency_ms = (
            perf_counter() - start
        ) * 1000

        print("\n--- FINAL ANSWER ---")
        print(response.content)

        print("\n--- LATENCY ---")
        print(f"{latency_ms / 1000:.2f} seconds")


import json

from itertools import combinations
from time import perf_counter

from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
)

from agent.builder import build_model
from agent.config import Settings

from services.rag import enrich_query
from tools.rag_tool import provide_passages


QUERY_GENERATION_PROMPT = """

You generate technical search queries for a scientific
knowledge base about C-MAPSS turbofan engines.

Do not answer the user's question.

Identify the scientific information required.

PHYSICAL QUERIES

1. Identify the measured quantities and their locations.

2. Identify the physical component or process connecting
   these measurement locations.

3. Identify the physical principles governing that
   component or process.

4. Identify the physical parameters, equations and
   relationships necessary to explain the observations.

5. Generate a concise technical search query containing
   these engineering concepts.

Use domain-specific technical keywords rather than
long natural-language questions.

Do not merely expand sensor identifiers into their
definitions.

Do not assume a failure mechanism or introduce an
unsupported causal explanation.


STATISTICAL QUERIES

Identify the statistical methods necessary to analyze
the requested observations.

Use relevant mathematical and statistical terminology.

Do not confuse statistical relationships with physical
causality.


OUTPUT

Generate one or two concise queries in English,
depending on the scientific information required.

Separate physical and statistical queries when both
are necessary.

Return only valid JSON:

{
    "queries": [
        {
            "purpose": "physical",
            "question": "Technical search query"
        },
        {
            "purpose": "statistical",
            "question": "Statistical search query"
        }
    ]
}

"""


def generate_documentation_queries(
    question: str,
) -> list[dict]:
    """Generate targeted RAG queries using Qwen."""

    settings = Settings.from_env()

    model = build_model(settings)

    enriched_question = enrich_query(question)

    print("\n--- ENRICHED USER QUESTION ---")
    print(enriched_question)

    response = model.invoke([
        SystemMessage(
            content=QUERY_GENERATION_PROMPT
        ),
        HumanMessage(
            content=enriched_question
        ),
    ])

    content = response.content

    if not isinstance(content, str):
        raise ValueError("Unexpected model response type.")

    content = content.strip()

    # Remove optional Markdown JSON fences.
    if content.startswith("```"):

        lines = content.splitlines()

        if lines[-1].strip() == "```":
            content = "\n".join(lines[1:-1])

    print("\n--- RAW QWEN RESPONSE ---")
    print(content)

    data = json.loads(content)

    queries = data["queries"]

    if not isinstance(queries, list):
        raise ValueError("Queries must be a list.")

    if not 1 <= len(queries) <= 2:
        raise ValueError("Expected one or two queries.")

    purposes = set()
    questions = set()

    for query in queries:

        if query["purpose"] not in (
            "physical",
            "statistical",
        ):
            raise ValueError("Invalid query purpose.")

        if query["purpose"] in purposes:
            raise ValueError("Duplicate query purpose.")

        if not query["question"].strip():
            raise ValueError("Empty generated query.")

        normalized = query["question"].strip().casefold()

        if normalized in questions:
            raise ValueError("Duplicate generated query.")

        purposes.add(query["purpose"])
        questions.add(normalized)

    return queries


def retrieve_test_passages(
    name: str,
    question: str,
) -> dict:
    """Retrieve and display passages for one test query."""

    print("\n" + "=" * 80)
    print("CONFIGURATION:", name)
    print("=" * 80)

    print("\nQUERY:")
    print(question)

    start = perf_counter()

    passages = provide_passages(question)[:5]

    latency_ms = (
        perf_counter() - start
    ) * 1000

    chunk_ids = [
        passage["chunk_id"]
        for passage in passages
    ]

    assert all(chunk_ids)

    assert len(chunk_ids) == len(set(chunk_ids)), (
        "Duplicate chunks within the same retrieval."
    )

    for rank, passage in enumerate(
        passages,
        start=1,
    ):

        content = passage["content"]

        print("\n" + "-" * 80)

        print("Rank:", rank)

        print(
            "Chunk ID:",
            passage["chunk_id"],
        )

        print(
            "Fiche ID:",
            passage.get("fiche_id"),
        )

        print(
            "Title:",
            passage.get("title"),
        )

        print(
            "Characters:",
            len(content),
        )

        print("\nContent:")
        print(content)

    print("\n--- RETRIEVAL METRICS ---")

    print("Number of passages:", len(passages))

    print(
        "Retrieval latency:",
        round(latency_ms, 2),
        "ms",
    )

    return {
        "question": question,
        "passages": passages,
        "chunk_ids": chunk_ids,
        "latency_ms": latency_ms,
    }


def compare_query_results(
    results: dict,
) -> None:
    """Compare retrieved chunk identities across queries."""

    print("\n" + "=" * 80)
    print("RETRIEVAL OVERLAP ANALYSIS")
    print("=" * 80)

    for name_a, name_b in combinations(results, 2):

        ids_a = set(
            results[name_a]["chunk_ids"]
        )

        ids_b = set(
            results[name_b]["chunk_ids"]
        )

        common = ids_a & ids_b
        union = ids_a | ids_b

        only_a = ids_a - ids_b
        only_b = ids_b - ids_a

        jaccard = (
            len(common) / len(union)
            if union else 0.0
        )

        print(f"\n{name_a} VS {name_b}")

        print("Common chunks:", len(common))

        print(
            f"Only in {name_a}:",
            len(only_a),
        )

        print(
            f"Only in {name_b}:",
            len(only_b),
        )

        print("Union size:", len(union))

        print(
            "Jaccard similarity:",
            f"{jaccard:.2%}",
        )

        print(
            "Identical ranking:",
            results[name_a]["chunk_ids"]
            == results[name_b]["chunk_ids"],
        )

        print("\nCommon chunk IDs:")

        for chunk_id in sorted(common):
            print(chunk_id)


def test_documentation_query_generation():
    """Evaluate autonomous scientific query formulation."""

    question = (
        "Analyse the evolution of T24 and T30 "
        "into the dataset and explain the "
        "relationship between T24 and T30 "
        "and the impact on their evolution."
    )

    manual_query = (
        "High-pressure compressor inlet and outlet "
        "total temperature relationship, compression "
        "work, pressure ratio and isentropic efficiency."
    )

    # Step 1: Let Qwen formulate documentation queries.
    start = perf_counter()

    generated_queries = (
        generate_documentation_queries(question)
    )

    generation_latency_ms = (
        perf_counter() - start
    ) * 1000

    print("\n--- GENERATED QUERIES ---")

    for query in generated_queries:

        print(
            query["purpose"],
            ":",
            query["question"],
        )

    print(
        "Query generation latency:",
        round(generation_latency_ms, 2),
        "ms",
    )

    # Step 2: Retrieve using the original user question.
    results = {
        "A_BASELINE": retrieve_test_passages(
            "A_BASELINE",
            question,
        )
    }

    # Step 3: Retrieve using Qwen-generated queries.
    for query in generated_queries:

        name = (
            "B_PHYSICAL"
            if query["purpose"] == "physical"
            else "C_STATISTICAL"
        )

        results[name] = retrieve_test_passages(
            name,
            query["question"],
        )

    # Step 4: Retrieve using the manual reference query.
    results["D_MANUAL"] = retrieve_test_passages(
        "D_MANUAL",
        manual_query,
    )

    # Step 5: Compare all retrieval configurations.
    compare_query_results(results)

    print("\n--- LATENCY SUMMARY ---")

    print(
        f"Query generation: "
        f"{generation_latency_ms:.2f} ms"
    )

    for name, result in results.items():

        print(
            f"{name}: "
            f"{result['latency_ms']:.2f} ms"
        )

    print("\nQuery generation test completed.")


    