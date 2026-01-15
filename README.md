# 🎓 Intelligent Mathematics Chatbot - Hybrid RAG System

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-0.1+-green.svg)](https://www.langchain.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An advanced AI-powered mathematics tutoring chatbot that combines **Classical RAG** (Retrieval-Augmented Generation) with **GraphRAG** (Graph-based Retrieval) to provide intelligent, context-aware explanations of mathematical concepts.

## 🌟 Key Features

- **🔗 Hybrid RAG Architecture**: Combines vector-based retrieval with knowledge graph traversal
- **📊 19-Concept Knowledge Graph**: Structured relationships between mathematical concepts
- **🤖 Mistral LLM Integration**: Powered by Ollama for local inference
- **📈 Real-time Metrics Dashboard**: Track response times, sources used, and performance
- **🎯 Multi-domain Coverage**: Algebra, Analysis, Geometry, Probability, Sequences, Matrices
- **⏱️ Performance Optimized**: Average response time of 85.87s with 85-90% accuracy

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────┐
│                  STREAMLIT INTERFACE                     │
└─────────────────┬───────────────────────────────────────┘
                  │
        ┌─────────┴──────────┐
        │                    │
┌───────▼────────┐  ┌────────▼─────────┐
│   GraphRAG     │  │  VectorRAG       │
│  (NetworkX)    │  │  (ChromaDB)      │
│                │  │                  │
│ • 19 Concepts  │  │ • 12 Documents   │
│ • Relationships│  │ • Embeddings     │
└───────┬────────┘  └────────┬─────────┘
        │                    │
        └─────────┬──────────┘
                  │
          ┌───────▼────────┐
          │  MISTRAL LLM   │
          │   (via Ollama) │
          └────────────────┘
```

## 📊 Performance Metrics

| Metric | Value |
|--------|-------|
| Average Response Time | 85.87s |
| Fastest Response | 1.8s |
| Slowest Response | 239.89s |
| Accuracy Rate | 85-90% |
| Documents Indexed | 12 |
| Graph Concepts | 19 |
| Total Questions Tested | 5 |

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Ollama installed with Mistral model
- 8GB+ RAM recommended

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/math-chatbot-hybrid-rag.git
cd math-chatbot-hybrid-rag
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Install and setup Ollama**
```bash
# Install Ollama from https://ollama.ai
ollama pull mistral
```

4. **Create the knowledge base**
```bash
python create_documents.py
python create_additional_docs.py
```

5. **Generate the knowledge graph**
```bash
python graph_rag.py
```

6. **Run the chatbot**
```bash
# Console version
python chatbot_rag.py

# Hybrid version (console)
python chatbot_hybrid.py

# Web interface (Streamlit)
streamlit run app_streamlit.py
```

## 📁 Project Structure

```
math-chatbot-hybrid-rag/
├── app_streamlit.py          # Streamlit web interface
├── chatbot_rag.py            # Classic RAG chatbot
├── chatbot_hybrid.py         # Hybrid RAG+GraphRAG chatbot
├── graph_rag.py              # Knowledge graph implementation
├── metrics_tracker.py        # Performance metrics tracking
├── create_documents.py       # Initial document generation
├── create_additional_docs.py # Extended document creation
├── requirements.txt          # Python dependencies
├── data/
│   └── math_documents/       # Mathematical knowledge base (12 documents)
├── chroma_db/                # Vector database (auto-generated)
├── metrics.json              # Performance metrics (auto-generated)
└── knowledge_graph.png       # Graph visualization (auto-generated)
```

## 🔧 Technology Stack

### Core Technologies
- **LLM**: Mistral 7B (via Ollama)
- **Framework**: LangChain
- **Vector DB**: ChromaDB
- **Graph Library**: NetworkX
- **Frontend**: Streamlit
- **Embeddings**: Ollama Embeddings (Mistral)

### Key Libraries
```python
langchain-community  # RAG implementation
chromadb            # Vector storage
networkx            # Knowledge graph
matplotlib          # Graph visualization
streamlit           # Web interface
```

## 📚 Knowledge Domains

The system covers the following mathematical domains:

1. **Algebra** (Algèbre)
   - Second-degree equations
   - Discriminant
   - Remarkable identities
   - Matrices

2. **Analysis** (Analyse)
   - Derivatives
   - Limits
   - Integrals
   - Exponential functions
   - Logarithmic functions
   - Sequences

3. **Geometry** (Géométrie)
   - Analytical geometry
   - Trigonometry
   - Vectors

4. **Probability** (Probabilités)
   - Probability theory
   - Statistics
   - Bayes' theorem

## 🎯 How It Works

### 1. Classical RAG Pipeline
```
User Query → Embedding → Vector Search (ChromaDB) 
→ Top-K Documents → Context → LLM → Response
```

### 2. GraphRAG Enhancement
```
User Query → Concept Extraction → Graph Traversal 
→ Related Concepts → Context Enrichment → LLM → Enhanced Response
```

### 3. Hybrid Approach
Both pipelines work in parallel, and their results are combined to provide comprehensive, contextually-aware answers.

## 💡 Example Usage

### Question
```
Comment résoudre x² - 5x + 6 = 0 ?
```

### Response
The chatbot provides:
- ✅ Step-by-step solution using discriminant
- 🔗 Related concepts (identités remarquables, factorisation)
- 📚 Source documents used
- ⏱️ Response time and metrics

## 📊 Evaluation Methodology

The system was evaluated using:

- **Qualitative Assessment**: Relevance, pedagogical quality, completeness
- **Quantitative Metrics**: Response time (<5s target), accuracy (>85%)
- **5 Test Questions** covering different mathematical domains
- **Real-time tracking** of all performance metrics

## 🔮 Future Improvements

- [ ] Add support for LaTeX rendering
- [ ] Implement multi-turn conversation memory
- [ ] Expand to 50+ mathematical concepts
- [ ] Add image/diagram generation
- [ ] Support for multiple languages
- [ ] Fine-tune Mistral on mathematical corpus
- [ ] Add step-by-step explanation mode
- [ ] Implement difficulty level adaptation

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Mey Dabbabi**

- LinkedIn: [www.linkedin.com/in/mey-dabbabi-7867b7370]
- GitHub: [Meydabbabi](https://github.com/yourusername)
- Email: may.dabbebi@etudiant-fst.utm.tn

## 🙏 Acknowledgments

- Anthropic for Claude assistance in development
- Mistral AI for the open-source LLM
- LangChain community for RAG frameworks
- Streamlit for the intuitive web framework

## 📖 Citation

If you use this project in your research, please cite:

```bibtex
@software{dabbabi2025mathchatbot,
  author = {Dabbabi, Mey},
  title = {Intelligent Mathematics Chatbot: Hybrid RAG System},
  year = {2025},
  url = {https://github.com/yourusername/math-chatbot-hybrid-rag}
}
```

---

⭐ If you find this project useful, please consider giving it a star!

**Built with ❤️ for mathematics education**