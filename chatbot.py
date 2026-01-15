# Chatbot Mathématiques avec RAG

import os
from langchain_community.llms import Ollama
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate

print("🚀 Initialisation du chatbot mathématiques...")

# 1. Charger tous les documents mathématiques
documents = []
data_folder = "data/math_documents"

for filename in os.listdir(data_folder):
    if filename.endswith('.txt'):
        filepath = os.path.join(data_folder, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            documents.append(content)

print(f"📚 {len(documents)} documents chargés")

# 2. Découper les documents en chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
texts = text_splitter.create_documents(documents)
print(f"✂️ Documents découpés en {len(texts)} morceaux")

# 3. Créer les embeddings et la base vectorielle
print("🔢 Création des embeddings (ça peut prendre 1-2 minutes)...")
embeddings = OllamaEmbeddings(model="mistral")
vectorstore = Chroma.from_documents(
    documents=texts,
    embedding=embeddings,
    persist_directory="./chroma_db"
)
print("✅ Base vectorielle créée!")

# 4. Configurer le modèle LLM
llm = Ollama(model="mistral", temperature=0.3)

# 5. Créer le prompt personnalisé
template = """Tu es un professeur de mathématiques expert et pédagogue.

Contexte (informations pertinentes) :
{context}

Question de l'étudiant : {question}

Instructions :
- Réponds de manière claire et pédagogique
- Explique étape par étape si c'est un problème à résoudre
- Utilise des exemples si nécessaire
- Si tu ne trouves pas la réponse dans le contexte, dis-le honnêtement
- Cite les formules et théorèmes utilisés

Réponse :"""

QA_PROMPT = PromptTemplate(
    template=template,
    input_variables=["context", "question"]
)

# 6. Créer la chaîne RAG
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=vectorstore.as_retriever(search_kwargs={"k": 3}),
    chain_type_kwargs={"prompt": QA_PROMPT},
    return_source_documents=True
)

print("\n✅ Chatbot prêt! Pose tes questions mathématiques!\n")
print("=" * 60)

# 7. Boucle de conversation
while True:
    question = input("\n🎓 Ta question (ou 'exit' pour quitter) : ")
    
    if question.lower() in ['exit', 'quit', 'bye']:
        print("👋 Au revoir!")
        break
    
    if not question.strip():
        continue
    
    print("\n🤔 Réflexion en cours...")
    result = qa_chain.invoke({"query": question})
    
    print("\n💡 Réponse :")
    print("-" * 60)
    print(result['result'])
    print("-" * 60)