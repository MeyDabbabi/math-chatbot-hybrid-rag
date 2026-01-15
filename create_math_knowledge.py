import os

# Créer le dossier
os.makedirs("data/math_documents", exist_ok=True)

# Document 1: Équations du second degré
doc1 = """
# Équations du second degré

Forme générale: ax² + bx + c = 0 (avec a ≠ 0)

Discriminant: Δ = b² - 4ac

Solutions:
- Si Δ > 0: deux solutions réelles
  x₁ = (-b + √Δ) / (2a)
  x₂ = (-b - √Δ) / (2a)

- Si Δ = 0: une solution double
  x = -b / (2a)

- Si Δ < 0: pas de solution réelle

Exemple: x² - 5x + 6 = 0
a=1, b=-5, c=6
Δ = 25 - 24 = 1
x₁ = (5+1)/2 = 3
x₂ = (5-1)/2 = 2
"""

# Document 2: Identités remarquables
doc2 = """
# Identités remarquables

(a + b)² = a² + 2ab + b²
(a - b)² = a² - 2ab + b²
(a + b)(a - b) = a² - b²

Exemple: (x + 3)² = x² + 6x + 9
"""

# Document 3: Dérivées
doc3 = """
# Dérivées

Dérivées usuelles:
- (xⁿ)' = n·xⁿ⁻¹
- (eˣ)' = eˣ
- (ln x)' = 1/x
- (sin x)' = cos x
- (cos x)' = -sin x

Règles:
- (u+v)' = u' + v'
- (uv)' = u'v + uv'

Exemple: f(x) = x² + 3x
f'(x) = 2x + 3
"""

# Document 4: Trigonométrie
doc4 = """
# Trigonométrie

sin²(x) + cos²(x) = 1
tan(x) = sin(x)/cos(x)

Angles remarquables:
sin(0°) = 0, cos(0°) = 1
sin(30°) = 1/2, cos(30°) = √3/2
sin(45°) = √2/2, cos(45°) = √2/2
sin(60°) = √3/2, cos(60°) = 1/2
sin(90°) = 1, cos(90°) = 0
"""

# Document 5: Limites
doc5 = """
# Limites

Règles de calcul:
lim(u+v) = lim(u) + lim(v)
lim(u×v) = lim(u) × lim(v)
lim(u/v) = lim(u) / lim(v) si lim(v) ≠ 0

Formes indéterminées: 0/0, ∞/∞, ∞-∞
"""

# Document 6: Intégrales
doc6 = """
# Intégrales

Primitives usuelles:
∫ xⁿ dx = xⁿ⁺¹/(n+1) + C
∫ eˣ dx = eˣ + C
∫ 1/x dx = ln|x| + C
∫ cos(x) dx = sin(x) + C
∫ sin(x) dx = -cos(x) + C
"""

# Sauvegarder les documents
documents = [doc1, doc2, doc3, doc4, doc5, doc6]
noms = ["equations", "identites", "derivees", "trigo", "limites", "integrales"]

for i, (doc, nom) in enumerate(zip(documents, noms)):
    filepath = f"data/math_documents/{nom}.txt"
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(doc)
    print(f"✅ Créé: {filepath}")

print("\n🎓 Base de connaissances mathématiques créée!")
print(f"📁 {len(documents)} documents créés")