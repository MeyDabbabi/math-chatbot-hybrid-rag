import os
from langchain_community.llms import Ollama
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from graph_rag import MathKnowledgeGraph

print("🚀 Initialisation du chatbot HYBRID (RAG + GraphRAG)...")

# 1. Initialiser le graphe de connaissances
print("🔗 Chargement du graphe de connaissances...")
knowledge_graph = MathKnowledgeGraph()

# 2. Charger les documents (RAG classique)
documents = []
data_folder = "data/math_documents"

for filename in os.listdir(data_folder):
    if filename.endswith('.txt'):
        filepath = os.path.join(data_folder, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            documents.append(content)

print(f"📚 {len(documents)} documents chargés")

# 3. Découper et créer la base vectorielle
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
texts = text_splitter.create_documents(documents)
print(f"✂️ Documents découpés en {len(texts)} morceaux")

print("🔢 Création des embeddings...")
embeddings = OllamaEmbeddings(model="mistral")
vectorstore = Chroma.from_documents(
    documents=texts,
    embedding=embeddings,
    persist_directory="./chroma_db"
)
print("✅ Base vectorielle créée!")

# 4. Configurer le LLM
llm = Ollama(model="mistral", temperature=0.3)

# 5. Fonction hybride : RAG + GraphRAG
def hybrid_search(query: str):
    """Combine recherche vectorielle et graphe de connaissances"""
    
    # A. Recherche dans le graphe
    graph_concepts = knowledge_graph.search_by_query(query)
    graph_info = ""
    
    if graph_concepts:
        graph_info = f"\n📊 CONCEPTS LIÉS (GraphRAG):\n"
        for concept in graph_concepts[:5]:  # Top 5
            info = knowledge_graph.get_concept_info(concept)
            related = ", ".join(info.get('related_to', [])[:3])
            graph_info += f"- {concept} (lié à: {related})\n"
    
    # B. Recherche vectorielle (RAG classique)
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    docs = retriever.get_relevant_documents(query)
    
    return graph_info, docs

# 6. Prompt amélioré avec GraphRAG
template = """Tu es un professeur de mathématiques expert et pédagogue.

{graph_info}

Contexte (documents pertinents) :
{context}

Question de l'étudiant : {question}

Instructions :
- Utilise AUSSI les concepts liés du graphe pour enrichir ta réponse
- Réponds de manière claire et pédagogique
- Explique étape par étape
- Mentionne les concepts connexes quand c'est pertinent
- Cite les formules et théorèmes

Réponse :"""

QA_PROMPT = PromptTemplate(
    template=template,
    input_variables=["graph_info", "context", "question"]
)

print("\n✅ Chatbot HYBRID prêt! (RAG Classique + GraphRAG)")
print("=" * 70)

# 7. Boucle de conversation
while True:
    question = input("\n🎓 Ta question (ou 'exit' pour quitter) : ")
    
    if question.lower() in ['exit', 'quit', 'bye']:
        print("👋 Au revoir!")
        break
    
    if not question.strip():
        continue
    
    print("\n🤔 Réflexion en cours (Hybrid RAG + GraphRAG)...")
    
    # Recherche hybride
    graph_info, docs = hybrid_search(question)
    
    # Préparer le contexte
    context = "\n\n".join([doc.page_content for doc in docs])
    
    # Générer la réponse
    prompt_text = QA_PROMPT.format(
        graph_info=graph_info,
        context=context,
        question=question
    )
    
    response = llm.invoke(prompt_text)
    
    print("\n💡 Réponse :")
    print("-" * 70)
    print(response)
    print("-" * 70)
    
    if graph_info:
        print(graph_info)