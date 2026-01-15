import networkx as nx
import matplotlib.pyplot as plt
from typing import List, Dict
import json

class MathKnowledgeGraph:
    """Graphe de connaissances mathématiques"""
    
    def __init__(self):
        self.graph = nx.DiGraph()
        self._build_graph()
    
    def _build_graph(self):
        """Construire le graphe de connaissances"""
        
        # Nœuds (concepts mathématiques)
        concepts = [
            # Algèbre
            ("equations_2nd_degre", {"type": "concept", "domaine": "algebre", "niveau": "lycee"}),
            ("discriminant", {"type": "formule", "domaine": "algebre", "niveau": "lycee"}),
            ("identites_remarquables", {"type": "formule", "domaine": "algebre", "niveau": "lycee"}),
            
            # Analyse
            ("derivees", {"type": "concept", "domaine": "analyse", "niveau": "lycee"}),
            ("limites", {"type": "concept", "domaine": "analyse", "niveau": "lycee"}),
            ("integrales", {"type": "concept", "domaine": "analyse", "niveau": "universite"}),
            ("fonctions_exp", {"type": "concept", "domaine": "analyse", "niveau": "lycee"}),
            ("fonctions_ln", {"type": "concept", "domaine": "analyse", "niveau": "lycee"}),
            
            # Géométrie
            ("geometrie_analytique", {"type": "concept", "domaine": "geometrie", "niveau": "lycee"}),
            ("trigonometrie", {"type": "concept", "domaine": "geometrie", "niveau": "lycee"}),
            ("vecteurs", {"type": "concept", "domaine": "geometrie", "niveau": "lycee"}),
            
            # Probabilités
            ("probabilites", {"type": "concept", "domaine": "proba", "niveau": "lycee"}),
            ("statistiques", {"type": "concept", "domaine": "proba", "niveau": "lycee"}),
            ("loi_bayes", {"type": "formule", "domaine": "proba", "niveau": "lycee"}),
            
            # Suites
            ("suites", {"type": "concept", "domaine": "analyse", "niveau": "lycee"}),
            ("suite_arithmetique", {"type": "concept", "domaine": "analyse", "niveau": "lycee"}),
            ("suite_geometrique", {"type": "concept", "domaine": "analyse", "niveau": "lycee"}),
            
            # Matrices
            ("matrices", {"type": "concept", "domaine": "algebre", "niveau": "universite"}),
            ("determinant", {"type": "formule", "domaine": "algebre", "niveau": "universite"}),
        ]
        
        # Ajouter les nœuds
        for concept, attrs in concepts:
            self.graph.add_node(concept, **attrs)
        
        # Relations (arêtes)
        relations = [
            # Équations du 2nd degré
            ("equations_2nd_degre", "discriminant", {"relation": "utilise"}),
            ("discriminant", "equations_2nd_degre", {"relation": "permet_resoudre"}),
            
            # Identités remarquables
            ("identites_remarquables", "equations_2nd_degre", {"relation": "aide_factoriser"}),
            
            # Analyse
            ("derivees", "limites", {"relation": "prerequis"}),
            ("limites", "integrales", {"relation": "prerequis"}),
            ("derivees", "integrales", {"relation": "lie_par", "detail": "theoreme_fondamental"}),
            
            # Fonctions
            ("fonctions_exp", "derivees", {"relation": "a_pour_derivee", "formule": "exp'=exp"}),
            ("fonctions_ln", "derivees", {"relation": "a_pour_derivee", "formule": "ln'=1/x"}),
            ("fonctions_exp", "fonctions_ln", {"relation": "fonction_reciproque"}),
            
            # Géométrie
            ("geometrie_analytique", "vecteurs", {"relation": "utilise"}),
            ("trigonometrie", "geometrie_analytique", {"relation": "applique_dans"}),
            
            # Probabilités
            ("probabilites", "loi_bayes", {"relation": "contient"}),
            ("statistiques", "probabilites", {"relation": "utilise"}),
            
            # Suites
            ("suites", "suite_arithmetique", {"relation": "type_de"}),
            ("suites", "suite_geometrique", {"relation": "type_de"}),
            ("suite_geometrique", "fonctions_exp", {"relation": "lie_a"}),
            ("suites", "limites", {"relation": "utilise"}),
            
            # Matrices
            ("matrices", "determinant", {"relation": "utilise"}),
            ("matrices", "equations_2nd_degre", {"relation": "generalise"}),
        ]
        
        # Ajouter les relations
        for source, target, attrs in relations:
            self.graph.add_edge(source, target, **attrs)
    
    def find_related_concepts(self, concept: str, depth: int = 2) -> List[str]:
        """Trouver les concepts liés à un concept donné"""
        if concept not in self.graph:
            return []
        
        related = set()
        
        # Voisins directs
        neighbors = list(self.graph.neighbors(concept))
        predecessors = list(self.graph.predecessors(concept))
        
        related.update(neighbors)
        related.update(predecessors)
        
        # Voisins de niveau 2 si demandé
        if depth >= 2:
            for neighbor in neighbors + predecessors:
                related.update(self.graph.neighbors(neighbor))
                related.update(self.graph.predecessors(neighbor))
        
        related.discard(concept)  # Enlever le concept lui-même
        return list(related)
    
    def get_concept_info(self, concept: str) -> Dict:
        """Obtenir les informations d'un concept"""
        if concept not in self.graph:
            return {}
        
        return {
            "concept": concept,
            "attributes": dict(self.graph.nodes[concept]),
            "related_to": list(self.graph.neighbors(concept)),
            "related_from": list(self.graph.predecessors(concept))
        }
    
    def find_path(self, concept1: str, concept2: str) -> List[str]:
        """Trouver un chemin entre deux concepts"""
        try:
            path = nx.shortest_path(self.graph, concept1, concept2)
            return path
        except (nx.NetworkXNoPath, nx.NodeNotFound):
            return []
    
    def get_concepts_by_domain(self, domain: str) -> List[str]:
        """Obtenir tous les concepts d'un domaine"""
        concepts = []
        for node, attrs in self.graph.nodes(data=True):
            if attrs.get('domaine') == domain:
                concepts.append(node)
        return concepts
    
    def visualize_graph(self, save_path: str = "knowledge_graph.png"):
        """Visualiser le graphe"""
        plt.figure(figsize=(20, 15))
        
        # Couleurs par domaine
        color_map = {
            'algebre': '#FF6B6B',
            'analyse': '#4ECDC4',
            'geometrie': '#45B7D1',
            'proba': '#FFA07A'
        }
        
        node_colors = [color_map.get(self.graph.nodes[node].get('domaine', ''), '#95E1D3') 
                      for node in self.graph.nodes()]
        
        pos = nx.spring_layout(self.graph, k=2, iterations=50)
        
        nx.draw(self.graph, pos, 
                node_color=node_colors,
                node_size=3000,
                with_labels=True,
                font_size=8,
                font_weight='bold',
                arrows=True,
                edge_color='gray',
                arrowsize=20,
                arrowstyle='->')
        
        plt.title("Graphe de Connaissances Mathématiques", fontsize=16, fontweight='bold')
        plt.tight_layout()
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        print(f"✅ Graphe sauvegardé dans: {save_path}")
        plt.close()
    
    def search_by_query(self, query: str) -> List[str]:
        """Rechercher des concepts pertinents pour une requête"""
        query_lower = query.lower()
        relevant_concepts = []
        
        # Mapper les mots-clés vers les concepts
        keyword_mapping = {
            'equation': ['equations_2nd_degre'],
            'discriminant': ['discriminant'],
            'identite': ['identites_remarquables'],
            'derivee': ['derivees'],
            'limite': ['limites'],
            'integrale': ['integrales'],
            'exponentielle': ['fonctions_exp'],
            'logarithme': ['fonctions_ln'],
            'ln': ['fonctions_ln'],
            'geometrie': ['geometrie_analytique'],
            'trigo': ['trigonometrie'],
            'vecteur': ['vecteurs'],
            'probabilite': ['probabilites'],
            'statistique': ['statistiques'],
            'bayes': ['loi_bayes'],
            'suite': ['suites', 'suite_arithmetique', 'suite_geometrique'],
            'matrice': ['matrices'],
            'determinant': ['determinant']
        }
        
        for keyword, concepts in keyword_mapping.items():
            if keyword in query_lower:
                relevant_concepts.extend(concepts)
        
        # Ajouter les concepts liés
        extended_concepts = set(relevant_concepts)
        for concept in relevant_concepts:
            extended_concepts.update(self.find_related_concepts(concept, depth=1))
        
        return list(extended_concepts)


# Test du graphe
if __name__ == "__main__":
    print("🔗 Création du graphe de connaissances mathématiques...")
    
    graph = MathKnowledgeGraph()
    
    print(f"📊 Statistiques:")
    print(f"   - Nœuds (concepts): {graph.graph.number_of_nodes()}")
    print(f"   - Arêtes (relations): {graph.graph.number_of_edges()}")
    
    # Visualiser le graphe
    print("\n🎨 Génération de la visualisation...")
    graph.visualize_graph()
    
    # Tests
    print("\n🧪 Tests:")
    
    print("\n1. Concepts liés aux équations du 2nd degré:")
    related = graph.find_related_concepts("equations_2nd_degre")
    print(f"   {related}")
    
    print("\n2. Concepts du domaine 'analyse':")
    analyse_concepts = graph.get_concepts_by_domain("analyse")
    print(f"   {analyse_concepts}")
    
    print("\n3. Chemin entre 'derivees' et 'integrales':")
    path = graph.find_path("derivees", "integrales")
    print(f"   {' → '.join(path)}")
    
    print("\n4. Recherche pour 'Comment calculer une dérivée?':")
    results = graph.search_by_query("Comment calculer une dérivée?")
    print(f"   Concepts pertinents: {results}")
    
    print("\n✅ GraphRAG créé avec succès!")