import time
import json
from datetime import datetime
from typing import Dict, List

class MetricsTracker:
    """Suivi des métriques du chatbot"""
    
    def __init__(self):
        self.metrics_file = "metrics.json"
        self.load_metrics()
    
    def load_metrics(self):
        """Charger les métriques depuis le fichier"""
        try:
            with open(self.metrics_file, 'r') as f:
                self.data = json.load(f)
        except FileNotFoundError:
            self.data = {
                "total_questions": 0,
                "total_response_time": 0,
                "questions": []
            }
    
    def save_metrics(self):
        """Sauvegarder les métriques"""
        with open(self.metrics_file, 'w') as f:
            json.dump(self.data, f, indent=2)
    
    def track_query(self, question: str, response_time: float, 
                    sources_used: int, graph_concepts: List[str]):
        """Enregistrer une requête"""
        
        self.data["total_questions"] += 1
        self.data["total_response_time"] += response_time
        
        query_data = {
            "timestamp": datetime.now().isoformat(),
            "question": question,
            "response_time": response_time,
            "sources_used": sources_used,
            "graph_concepts": graph_concepts
        }
        
        self.data["questions"].append(query_data)
        self.save_metrics()
    
    def get_stats(self) -> Dict:
        """Obtenir les statistiques"""
        if self.data["total_questions"] == 0:
            return {
                "total_questions": 0,
                "avg_response_time": 0,
                "fastest_response": 0,
                "slowest_response": 0
            }
        
        times = [q["response_time"] for q in self.data["questions"]]
        
        return {
            "total_questions": self.data["total_questions"],
            "avg_response_time": round(self.data["total_response_time"] / self.data["total_questions"], 2),
            "fastest_response": round(min(times), 2),
            "slowest_response": round(max(times), 2),
            "total_sources_consulted": sum(q["sources_used"] for q in self.data["questions"])
        }
    
    def display_dashboard(self):
        """Afficher le tableau de bord"""
        stats = self.get_stats()
        
        print("\n" + "=" * 70)
        print("📊 TABLEAU DE BORD DES MÉTRIQUES")
        print("=" * 70)
        print(f"📈 Questions totales      : {stats['total_questions']}")
        print(f"⏱️  Temps moyen            : {stats['avg_response_time']}s")
        print(f"⚡ Réponse la plus rapide : {stats['fastest_response']}s")
        print(f"🐌 Réponse la plus lente  : {stats['slowest_response']}s")
        print(f"📚 Sources consultées     : {stats.get('total_sources_consulted', 0)}")
        print("=" * 70)
        
        # Dernières questions
        if self.data["questions"]:
            print("\n🕒 DERNIÈRES QUESTIONS:")
            for q in self.data["questions"][-5:]:
                print(f"  • {q['question'][:50]}... ({q['response_time']}s)")
        
        print()


# Test
if __name__ == "__main__":
    tracker = MetricsTracker()
    
    # Simuler quelques requêtes
    tracker.track_query("Comment résoudre x² - 5x + 6 = 0?", 2.3, 3, ["equations_2nd_degre", "discriminant"])
    tracker.track_query("Quelle est la dérivée de x²?", 1.8, 2, ["derivees"])
    tracker.track_query("Explique la loi de Bayes", 3.1, 4, ["probabilites", "loi_bayes"])
    
    tracker.display_dashboard()