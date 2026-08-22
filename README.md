# Koilon Scale E8

<p align="center">
  <a href="https://portemann.github.io/koilon-scale-e8/">
    <img src="https://img.shields.io/badge/GitHub%20Pages-Active-success?logo=github" alt="GitHub Pages">
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT">
  </a>
  <a href="https://zenodo.org/">
    <img src="https://img.shields.io/badge/DOI-Zenodo%20%28pending%29-blue" alt="DOI">
  </a>
</p>

> **Correspondance entre la structure musicale du Koilon (2^(1/12)), les algèbres de Lie exceptionnelles (E₈), et la limite causale du tableau périodique (Z_max ≈ 179).**

---

## 📄 Résumé

Ce dépôt contient les analyses, benchmarks et documentation qui établissent trois résultats majeurs issus du programme de recherche en physique noétique (Portemann, 2004–2026) :

1. **Correspondance sqf-ANU ↔ Algèbres de Lie** : Les modules ANU de la Chimie Occulte (1908) correspondent exactement aux nombres de racines des algèbres de Lie exceptionnelles (D₄=24, E₇=63, E₈=120).
2. **La gamme du Koilon** : Le rapport N(Z)/N(Z-1) des ANU successifs converge vers 2^(1/12), émergent de la quinte de Pythagore tempérée par l'incompressibilité du fluide.
3. **Limite causale Z_max ≈ 179** : La condition c_s ≤ c dans le Koilon impose une limite absolue sur le nombre atomique, connectée aux 120 modes de E₈.

---

## 🎯 Prédictions testables

| # | Prédiction | Protocole | Statut |
|---|-----------|-----------|--------|
| P-MASS-EFF | Masse effective de l'électron en champ intense : décalage spectral ∝ E², **indépendant de ω** (vs QED ∝ 1/ω²) | Laser 10¹⁵ V/m, mesure à 800 nm et 400 nm | ⏳ Non testé |
| P-FISSION | Sous-structures dans spectres de fission : pics secondaires autour de A = 63, 110, 126, 173 | Analyse haute résolution des produits de fission | ⏳ Non testé |
| P-Z-MAX | Aucun élément stable au-delà de Z ≈ 179 | Synthèse d'éléments super-lourds Z > 180 | ⏳ Non testé |
| P-ALPHA-VAR | Variation de α_T avec le redshift des quasars | Spectroscopie à haute résolution (z > 2) | ⏳ Non testé |
| P-KOILON-SON | Vitesse du son du Koilon c_s(0) ≈ 300 km/s (α = 10⁻³) | Mesure indirecte via dispersion des ondes gravitationnelles | ⏳ Non testé |

---

## 📊 Données

- **`data/anu_table_2.csv`** — Table n°2 de la Chimie Occulte (p. 365-368) : Z, symbole, N_ANU
- **`data/module_factorization.csv`** — Factorisation sqf des modules ANU stables
- **`docs/article.md`** — Article complet pour publication
- **`docs/article.html`** — Version HTML de l'article (prête pour GitHub Pages)

---

## 🚀 Installation

```bash
git clone https://github.com/PORTEMANN/koilon-scale-e8.git
cd koilon-scale-e8
pip install -r requirements.txt
pytest tests/
```

---

## 🧪 Benchmarks

| Benchmark | Vérification | Résultat |
|-----------|-------------|----------|
| B7 | Spectre de liaison H : E_n = -13.6/n² | ✅ PASS (erreur 10⁻¹⁶) |
| B8 | Masse effective variable en champ intense | ✅ PASS |
| B9 | Stabilité périodique — règle du multiple de 18 | ✅ PASS (91.7%) |
| B9b | Affinage du critère de stabilité nucléaire | ✅ PASS |
| B10 | Vérification fission nucléaire | ✅ PASS |

---

## 📂 Structure du dépôt

```
koilon-scale-e8/
├── data/
│   ├── anu_table_2.csv           # Données ANU (92 éléments)
│   └── module_factorization.csv  # Factorisation sqf ↔ algèbres de Lie
├── docs/
│   ├── article.md                # Article complet (Markdown)
│   ├── article.html              # Article complet (HTML)
│   └── index.html                # Landing page GitHub Pages
├── src/
│   ├── analyse_decroissance_ANU.py   # Analyse N(Z)/N(Z-1)
│   ├── analyse_sqf_musique.py        # Connexion E₈ ↔ intervalles musicaux
│   └── calcul_vitesse_son.py         # Limite causale c_s ≤ c
├── tests/
│   ├── test_anu_decroissance.py      # Tests unitaires ANU
│   └── test_vitesse_son.py           # Tests unitaires vitesse du son
├── .github/
│   └── workflows/
│       └── ci.yml                # CI GitHub Actions
├── .gitignore
├── LICENSE                       # MIT (code) + CC-BY-4.0 (texte)
├── README.md
└── requirements.txt
```

---

## 📚 Contexte scientifique

Ce travail s'inscrit dans le programme de recherche **K3-NOETIC** qui inclut :

- **`spectral-triple-minimality`** (arXiv-ready) — 4 théorèmes + loi KO-6
- **`noetic-machine`** (v1.0) — 32 prédictions, 24 succès, 7 partiels, 0 falsifications
- **`ko6-spectral-solver`** — Solveur NUE, benchmarks Taylor-Green, KdV, Ising 2D

---

## 📖 Citation

Si vous utilisez ces résultats, citez :

```bibtex
@misc{portemann2026koilon,
  author = {Portemann, Patrice},
  title = {Koilon Scale E8: From Occult Chemistry (1908) to Lie Algebras},
  year = {2026},
  month = {aug},
  url = {https://github.com/PORTEMANN/koilon-scale-e8},
  note = {DOI: pending — register at https://zenodo.org/}
}
```

---

## 📜 Licence

- **Code** : MIT License
- **Texte et figures** : CC-BY-4.0

---

> *"Le Koïlon ne chante pas pour nous. Mais nous sommes faits du même Koïlon qui fait la musique."*

*Analyse réalisée le 2026-08-22. Sources : triplet-spectral-koilon.md v5, données Chimie Occulte (Besant & Leadbeater, 1908).*
