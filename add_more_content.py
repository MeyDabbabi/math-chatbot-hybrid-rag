import os

os.makedirs("data/math_documents", exist_ok=True)

# PROBABILITÉS
proba = """
# Probabilités et Statistiques

## Probabilité d'un événement
P(A) = Nombre de cas favorables / Nombre de cas possibles

## Propriétés
- 0 ≤ P(A) ≤ 1
- P(A ∪ B) = P(A) + P(B) - P(A ∩ B)
- P(A') = 1 - P(A) (événement complémentaire)

## Probabilité conditionnelle
P(A|B) = P(A ∩ B) / P(B)

## Formule de Bayes
P(A|B) = [P(B|A) × P(A)] / P(B)

## Espérance mathématique
E(X) = Σ [xi × P(xi)]

## Variance
Var(X) = E(X²) - [E(X)]²

Exemple: Lancer un dé équilibré
P(obtenir 4) = 1/6
P(obtenir un nombre pair) = 3/6 = 1/2
"""

# GÉOMÉTRIE ANALYTIQUE
geometrie = """
# Géométrie Analytique

## Distance entre deux points
d = √[(x₂-x₁)² + (y₂-y₁)²]

## Équation d'une droite
Forme générale: ax + by + c = 0
Forme réduite: y = mx + p
où m est la pente et p l'ordonnée à l'origine

## Pente d'une droite
m = (y₂-y₁)/(x₂-x₁)

## Équation d'un cercle
(x-a)² + (y-b)² = r²
Centre: (a,b), Rayon: r

## Vecteurs
AB = (xB-xA, yB-yA)
||AB|| = √[(xB-xA)² + (yB-yA)²]

Produit scalaire: u·v = x₁x₂ + y₁y₂

Exemple: Distance entre A(1,2) et B(4,6)
d = √[(4-1)² + (6-2)²] = √[9+16] = √25 = 5
"""

# SUITES
suites = """
# Suites Numériques

## Suite arithmétique
uₙ = u₀ + n×r
où r est la raison

Somme: Sₙ = n × (u₀ + uₙ)/2

## Suite géométrique
uₙ = u₀ × qⁿ
où q est la raison

Somme: Sₙ = u₀ × (1-qⁿ⁺¹)/(1-q) si q≠1

## Convergence
Une suite converge vers L si:
lim(n→∞) uₙ = L

Exemple: uₙ = 2n + 3
u₀ = 3, u₁ = 5, u₂ = 7 (arithmétique, r=2)

Exemple: vₙ = 3 × 2ⁿ
v₀ = 3, v₁ = 6, v₂ = 12 (géométrique, q=2)
"""

# EXERCICES CORRIGÉS
exercices = """
# Exercices Corrigés

## EXERCICE 1: Équation du second degré
Résoudre: 2x² - 7x + 3 = 0

Solution:
a=2, b=-7, c=3
Δ = b² - 4ac = 49 - 24 = 25
Δ > 0, donc 2 solutions:
x₁ = (7+5)/4 = 3
x₂ = (7-5)/4 = 0.5

Réponse: x = 3 ou x = 0.5

## EXERCICE 2: Dérivée composée
Calculer la dérivée de f(x) = (2x+1)³

Solution:
On pose u = 2x+1, donc f = u³
f'(x) = 3u² × u'
f'(x) = 3(2x+1)² × 2
f'(x) = 6(2x+1)²

Réponse: f'(x) = 6(2x+1)²

## EXERCICE 3: Probabilités
Un sac contient 5 billes rouges et 3 billes bleues.
On tire 2 billes sans remise.
Quelle est la probabilité de tirer 2 billes rouges?

Solution:
P(1ère rouge) = 5/8
P(2ème rouge | 1ère rouge) = 4/7
P(2 rouges) = (5/8) × (4/7) = 20/56 = 5/14

Réponse: P = 5/14 ≈ 0.357

## EXERCICE 4: Limite
Calculer: lim(x→2) (x²-4)/(x-2)

Solution:
Forme indéterminée 0/0
Factorisation: x²-4 = (x-2)(x+2)
lim(x→2) (x-2)(x+2)/(x-2)
lim(x→2) (x+2) = 4

Réponse: lim = 4

## EXERCICE 5: Suite géométrique
uₙ = 5 × (1/2)ⁿ
Calculer u₃ et lim(n→∞) uₙ

Solution:
u₃ = 5 × (1/2)³ = 5 × 1/8 = 5/8 = 0.625

Pour la limite:
q = 1/2, |q| < 1
donc lim(n→∞) uₙ = 0

Réponse: u₃ = 0.625 et lim = 0
"""

# FONCTIONS AVANCÉES
fonctions = """
# Fonctions Avancées

## Fonction exponentielle
exp(x) = eˣ
Propriétés:
- eᵃ × eᵇ = eᵃ⁺ᵇ
- eᵃ / eᵇ = eᵃ⁻ᵇ
- (eᵃ)ᵇ = eᵃᵇ
- e⁰ = 1

## Fonction logarithme
ln(x) est la fonction réciproque de exp(x)
Propriétés:
- ln(ab) = ln(a) + ln(b)
- ln(a/b) = ln(a) - ln(b)
- ln(aᵇ) = b×ln(a)
- ln(e) = 1
- ln(1) = 0

## Équations exponentielles
eˣ = a ⇒ x = ln(a)
e²ˣ = 7 ⇒ 2x = ln(7) ⇒ x = ln(7)/2

## Équations logarithmiques
ln(x) = 2 ⇒ x = e²
ln(x+1) = 0 ⇒ x+1 = 1 ⇒ x = 0
"""

# MATRICES (niveau université)
matrices = """
# Matrices et Systèmes

## Matrice 2×2
A = [a b]
    [c d]

## Déterminant
det(A) = ad - bc

## Inverse d'une matrice 2×2
Si det(A) ≠ 0:
A⁻¹ = 1/det(A) × [d  -b]
                  [-c  a]

## Multiplication de matrices
(AB)ᵢⱼ = Σₖ Aᵢₖ × Bₖⱼ

## Résolution de systèmes
AX = B ⇒ X = A⁻¹B (si A inversible)

Exemple:
A = [2  1]    det(A) = 2×4 - 1×3 = 5
    [3  4]

A⁻¹ = 1/5 × [4  -1] = [0.8  -0.2]
            [-3  2]    [-0.6  0.4]
"""

# Sauvegarder tous les nouveaux documents
docs = {
    'probabilites': proba,
    'geometrie_analytique': geometrie,
    'suites': suites,
    'exercices_corriges': exercices,
    'fonctions_avancees': fonctions,
    'matrices': matrices
}

for nom, contenu in docs.items():
    filepath = f"data/math_documents/{nom}.txt"
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(contenu)
    print(f"✅ Créé: {filepath}")

print(f"\n🎓 {len(docs)} nouveaux documents ajoutés!")
print("📚 Total: 12 documents dans la base de connaissances")