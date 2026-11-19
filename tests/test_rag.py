
from src.services.rag import (
    create_embeddings,
    get_retriever,
    answer_with_rag
)


#create_embeddings([
#    "src/rag_documents/diagnostique_defaillances_composants_moteur.pdf",
#    "src/rag_documents/diagnostique_defauts_pieces_turboreacteur.pdf",
#    "src/rag_documents/922116025-Comment-fonctionne-un-turbofan.pdf",
#    "src/rag_documents/prediction_explications_capteurs.pdf",
#])



tests = [
    (
        "922116025-Comment-fonctionne-un-turbofan",
        "Quels sont les composants et le fonctionnement d'un moteur d'avion ?"
    ),
#    (
#        "diagnostique_defaillances_composants_moteur",
#        "À quoi peuvent être dues les erreurs de mesures ou les valeurs aberrantes sur les capteurs ?"
#    ),
#    (
#        "diagnostique_defauts_pieces_turboreacteur",
#        "À quoi peuvent être dues les erreurs de mesures ou les valeurs aberrantes ?"
#    ),
#    (
#        "prediction_explications_capteurs",
#        "Quels sont les différents capteurs enregistrés ?"
#    ),
]


for file_name, question in tests:

    print(f"\n{'=' * 60}")
    print(f"DOCUMENT : {file_name}")
    print(f"QUESTION : {question}")

    retriever = get_retriever(file_name)
    documents = retriever.invoke(question)

    print(f"Nombre de passages retrouvés : {len(documents)}")

    for i, doc in enumerate(documents, start=1):
        print(f"\n--- Passage {i} ---")
        texte = " ".join(doc.page_content.split())
        print(texte[:1000])
        #print("Métadonnées :", doc.metadata)
       # print("\n--- RÉPONSE GÉNÉRÉE PAR QWEN ---")

        #response = answer_with_rag(question, file_name)
        #print(response)
