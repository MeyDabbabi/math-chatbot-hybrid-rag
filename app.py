import streamlit as st
import os
from langchain_community.llms import Ollama
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
import time
from graph_rag import MathKnowledgeGraph
from metrics_tracker import MetricsTracker

# Configuration
st.set_page_config(
    page_title="🎓 Chatbot Mathématiques HYBRID",
    page_icon="🎓",
    layout="wide"
)

# CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1E40AF;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# Titre
st.markdown('<h1 class="main-header">🎓 Chatbot Mathématiques HYBRID</h1>', unsafe_allow_html=True)
st.markdown("### 🔗 RAG Classique + GraphRAG + Métriques")

# Initialisation
@st.cache_resource
def init_system():
    # Graphe
    knowledge_graph = MathKnowledgeGraph()
    
    # Documents
    documents = []
    data_folder = "data/math_documents"
    for filename in os.listdir(data_folder):
        if filename.endswith('.txt'):
            with open(os.path.join(data_folder, filename), 'r', encoding='utf-8') as f:
                documents.append(f.read())
    
    # RAG
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    texts = text_splitter.create_documents(documents)
    embeddings = OllamaEmbeddings(model="mistral")
    vectorstore = Chroma.from_documents(
        documents=texts,
        embedding=embeddings,
        persist_directory="./chroma_db"
    )
    
    llm = Ollama(model="mistral", temperature=0.3)
    
    template = """Tu es un professeur de mathématiques expert.

📊 Concepts liés (GraphRAG):
{graph_info}

📚 Contexte (documents):
{context}

❓ Question: {question}

Réponse claire et pédagogique:"""

    QA_PROMPT = PromptTemplate(
        template=template,
        input_variables=["graph_info", "context", "question"]
    )
    
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    
    return knowledge_graph, llm, QA_PROMPT, retriever, len(documents)

# Charger le système
kg, llm, prompt, retriever, num_docs = init_system()
tracker = MetricsTracker()

# Sidebar avec statistiques
with st.sidebar:
    st.header("📊 Statistiques en Temps Réel")
    
    stats = tracker.get_stats()
    
    st.metric("Questions Totales", stats['total_questions'])
    st.metric("Temps Moyen", f"{stats['avg_response_time']}s")
    
    if stats['total_questions'] > 0:
        st.metric("Réponse la plus rapide", f"{stats['fastest_response']}s")
        st.metric("Réponse la plus lente", f"{stats['slowest_response']}s")
    
    st.divider()
    
    st.markdown("""
    **🎯 Domaines:**
    - Algèbre, Analyse
    - Géométrie, Trigonométrie
    - Probabilités, Suites
    - Matrices, Fonctions
    
    **⚙️ Technologies:**
    - 🤖 Mistral LLM
    - 🔍 RAG Classique
    - 🔗 GraphRAG (19 concepts)
    - 📊 Métriques temps réel
    """)
    
    if st.button("🗑️ Réinitialiser les métriques"):
        tracker.data = {
            "total_questions": 0,
            "total_response_time": 0,
            "questions": []
        }
        tracker.save_metrics()
        st.success("Métriques réinitialisées!")
        st.rerun()

# Métriques principales
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("📚 Documents", num_docs)
with col2:
    st.metric("🔗 Concepts Graphe", "19")
with col3:
    st.metric("🤖 Modèle", "Mistral")
with col4:
    st.metric("📈 Questions", stats['total_questions'])

st.divider()

# Chat
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "metrics" in message:
            st.caption(f"⏱️ {message['metrics']['time']}s | 📚 {message['metrics']['sources']} sources | 🔗 {message['metrics']['concepts']} concepts")

if prompt_input := st.chat_input("💬 Posez votre question mathématique..."):
    # Message utilisateur
    st.session_state.messages.append({"role": "user", "content": prompt_input})
    with st.chat_message("user"):
        st.markdown(prompt_input)
    
    # Réponse
    with st.chat_message("assistant"):
        with st.spinner("🤔 Réflexion HYBRID (RAG + GraphRAG)..."):
            start_time = time.time()
            
            # GraphRAG
            graph_concepts = kg.search_by_query(prompt_input)
            graph_info = ""
            if graph_concepts:
                graph_info = "Concepts: " + ", ".join(graph_concepts[:5])
            
            # RAG
            docs = retriever.get_relevant_documents(prompt_input)
            context = "\n\n".join([doc.page_content for doc in docs])
            
            # Génération
            prompt_text = prompt.format(
                graph_info=graph_info,
                context=context,
                question=prompt_input
            )
            response = llm.invoke(prompt_text)
            
            end_time = time.time()
            response_time = round(end_time - start_time, 2)
            
            st.markdown(response)
            
            # Métriques
            metrics_info = {
                "time": response_time,
                "sources": len(docs),
                "concepts": len(graph_concepts)
            }
            
            st.caption(f"⏱️ Temps: {response_time}s | 📚 Sources: {len(docs)} | 🔗 Concepts: {len(graph_concepts)}")
            
            # Sauvegarder
            tracker.track_query(prompt_input, response_time, len(docs), graph_concepts[:5])
            
            # Expandable
            with st.expander("📖 Détails"):
                st.write("**Concepts GraphRAG:**", graph_concepts[:5])
                st.write("**Sources utilisées:**")
                for i, doc in enumerate(docs, 1):
                    st.text(f"{i}. {doc.page_content[:100]}...")
    
    st.session_state.messages.append({
        "role": "assistant",
        "content": response,
        "metrics": metrics_info
    })
    
    st.rerun()

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: gray;'>
    <p>🎓 Chatbot HYBRID | RAG + GraphRAG + Métriques | 2025-2026</p>
</div>
""", unsafe_allow_html=True)