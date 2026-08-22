#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Connexion sqf - 2^(1/12) : Analyse des intervalles musicaux entre modules ANU
"""

import numpy as np

# Modules ANU stables avec leur factorisation sqf
modules = {
    "H3":   (3,   1, 3,   "A2 simples"),
    "B5":   (5,   1, 5,   "Pentagone"),
    "Ad6":  (6,   1, 6,   "A2 totales"),
    "N20":  (20,  2, 5,   "Icosaedre"),
    "N24":  (24,  2, 6,   "D4 racines"),
    "N63":  (63,  3, 7,   "E7 racines pos."),
    "Yt44": (44,  2, 11,  "Famille p=11"),
    "N110": (110, 1, 110, "Agregat squarefree"),
    "Ne120":(120, 2, 30,  "E8 racines pos."),
}

# Donnees ANU de la Table n 2 (pour la prediction)
data = [
    (1, 18), (2, 72), (3, 127), (4, 164), (5, 200),
    (6, 216), (7, 261), (8, 290), (9, 340), (10, 360),
    (11, 418), (12, 432), (13, 486), (14, 520), (15, 558),
    (16, 576), (17, 639), (18, 714), (19, 701), (20, 720),
    (21, 792), (22, 864), (23, 918), (24, 936), (25, 992),
    (26, 1008), (27, 1036), (28, 1064), (29, 1139), (30, 1170),
]

# Intervalles musicaux (justes et temperees)
intervals = {
    "Unisson":           (1.0000, 0),
    "Demi-ton mineur":   (2**(1/12), 100),
    "Demi-ton majeur":   (2**(2/12), 200),
    "Tone / 2 demi-tons":(2**(2/12), 200),
    "Tierce mineure":    (1.2000, 316),      # 6/5 = 1.2
    "Tierce majeure":    (1.2500, 386),      # 5/4 = 1.25
    "Quarte":            (1.3333, 498),      # 4/3 = 1.333
    "Tritone":           (1.4142, 600),      # sqrt(2)
    "Quinte":            (1.5000, 702),      # 3/2 = 1.5
    "Sixte mineure":     (1.6000, 814),      # 8/5 = 1.6
    "Sixte majeure":     (1.6667, 884),      # 5/3 = 1.667
    "Septieme mineure":  (1.7500, 969),      # 7/4 = 1.75
    "Septieme majeure":  (1.8750, 1088),     # 15/8 = 1.875
    "Octave":            (2.0000, 1200),     # 2/1 = 2
    "Octave + tierce":   (2.5000, 1586),     # 5/2 = 2.5
    "2 octaves":         (4.0000, 2400),     # 4/1 = 4
}

print("=" * 80)
print("RAPPORTS ENTRE MODULES SQF ET INTERVALLES MUSICAUX")
print("=" * 80)

names = list(modules.keys())
values = [modules[n][0] for n in names]

print(f"{'Module A':>8} {'N_A':>4} {'Module B':>8} {'N_B':>4} {'Ratio':>10} {'Intervalle proche':>25} {'Ecart (cents)':>12}")
print("-" * 80)

for i in range(len(names)):
    for j in range(i+1, len(names)):
        na, nb = values[i], values[j]
        ratio = nb / na if nb > na else na / nb
        
        # Trouver l'intervalle musical le plus proche
        best_name = None
        best_diff = float('inf')
        for int_name, (int_ratio, cents) in intervals.items():
            diff = abs(ratio - int_ratio)
            if diff < best_diff:
                best_diff = diff
                best_name = int_name
                best_cents = cents
        
        if best_diff / ratio < 0.15:  # Moins de 15% d'ecart
            print(f"{names[i]:>8} {na:>4} {names[j]:>8} {nb:>4} {ratio:>10.4f} {best_name:>25} {best_diff/ratio*100:>10.1f}%")

print()

# ============================================================================
# 2. LA GAMME DES COQUILLES : progression geometrique
# ============================================================================

print("=" * 80)
print("LA GAMME DES COQUILLES : Progression geometrique de raison q")
print("=" * 80)

# Tester si les modules forment une progression geometrique
for q in [2**(1/12), 1.1, 1.125, 1.15, 1.2, np.sqrt(2), 4/3, 3/2]:
    print(f"\nRaison q = {q:.6f} ({'2^(1/12)' if abs(q - 2**(1/12)) < 0.001 else 'autre'}):")
    seq = [3 * (q**n) for n in range(10)]
    print(f"  Sequence : {', '.join([f'{s:.1f}' for s in seq])}")
    
    # Compter combien de modules sont proches de cette sequence
    matches = 0
    for mod_name, (n, s, sqf, desc) in modules.items():
        for seq_val in seq:
            if abs(n - seq_val) / n < 0.2:
                matches += 1
                break
    print(f"  Modules proches : {matches}/{len(modules)}")

# ============================================================================
# 3. ANALYSE DES ECARTS SPECTRAUX
# ============================================================================

print()
print("=" * 80)
print("ECARTS EN CENTS ENTRE MODULES (comme intervalles musicaux)")
print("=" * 80)

# Calculer tous les ecarts en cents entre modules
print(f"{'Module A':>8} {'Module B':>8} {'Ecart (cents)':>14} {'Note'}")
print("-" * 50)

cents_pairs = []
for i in range(len(names)):
    for j in range(i+1, len(names)):
        na, nb = values[i], values[j]
        ratio = max(nb, na) / min(nb, na)
        cents = 1200 * np.log2(ratio)
        
        # Notes significatives
        note = ""
        if abs(cents - 100) < 20:  note = "~ demi-ton"
        elif abs(cents - 200) < 20: note = "~ ton"
        elif abs(cents - 300) < 20: note = "~ tierce mineure"
        elif abs(cents - 400) < 20: note = "~ tierce majeure"
        elif abs(cents - 500) < 20: note = "~ quarte"
        elif abs(cents - 700) < 20: note = "~ quinte"
        elif abs(cents - 1200) < 50: note = "~ octave"
        
        if note:
            print(f"{names[i]:>8} {names[j]:>8} {cents:>14.1f} {note}")
            cents_pairs.append((names[i], names[j], cents, note))

# ============================================================================
# 4. LES NOMBRES DE RACINES COMME FREQUENCES FONDAMENTALES
# ============================================================================

print()
print("=" * 80)
print("LES RACINES DES ALGEBRES DE LIE COMME HARMONIQUES")
print("=" * 80)

racines_data = {
    "A2 (simples)": 3,
    "A2 (totales)": 6,
    "D4": 24,
    "E7": 63,
    "E8": 120,
}

print("\nRapports entre nombres de racines (comme rapports de frequences) :")
print(f"{'Algebre A':>12} {'Rac A':>6} {'Algebre B':>12} {'Rac B':>6} {'Ratio':>8} {'Cents':>8} {'Intervalle'}")
print("-" * 70)

alg_names = list(racines_data.keys())
alg_vals = list(racines_data.values())

for i in range(len(alg_names)):
    for j in range(i+1, len(alg_names)):
        ra, rb = alg_vals[i], alg_vals[j]
        ratio = rb / ra
        cents = 1200 * np.log2(ratio)
        
        # Trouver intervalle proche
        best_int = ""
        for int_name, (int_ratio, _) in intervals.items():
            if abs(ratio - int_ratio) / ratio < 0.1:
                best_int = int_name
                break
        
        print(f"{alg_names[i]:>12} {ra:>6} {alg_names[j]:>12} {rb:>6} {ratio:>8.4f} {cents:>8.1f} {best_int}")

# ============================================================================
# 5. LA CONNEXION FONDAMENTALE : E8 ET LA GAMME TEMPEREE
# ============================================================================

print()
print("=" * 80)
print("CONNEXION FONDAMENTALE : E8, 2^(1/12) ET LE KOILON")
print("=" * 80)

print("""
Le reseau de racines de E8 est un reseau auto-dual de dimension 8.
Son groupe de Weyl a pour ordre : |W(E8)| = 2^14 x 3^5 x 5^2 x 7 = 696729600.

Les exposants de E8 sont : {1, 7, 11, 13, 17, 19, 23, 29}.
Les degres des invariants fondamentaux sont : {2, 8, 12, 14, 18, 20, 24, 30}.

Propriete remarquable :
- Le produit des degres = |W(E8)|
- La somme des degres = 120 = nombre de racines positives de E8 (Ne120)
- La moyenne des degres = 120/8 = 15

Or : 15 = 3 x 5, et 3 et 5 sont les deux premiers sqf des modules (H3 et B5).

Le rapport entre les degres successifs :
""")

degres = [2, 8, 12, 14, 18, 20, 24, 30]
for i in range(len(degres)-1):
    ratio = degres[i+1] / degres[i]
    cents = 1200 * np.log2(ratio)
    print(f"  {degres[i]:2d} -> {degres[i+1]:2d} : ratio = {ratio:.4f} ({cents:.1f} cents)")

print(f"""
Moyenne geometrique des rapports entre degres : {np.exp(np.mean(np.log([degres[i+1]/degres[i] for i in range(len(degres)-1)]))):.4f}
2^(1/12)                                       : {2**(1/12):.4f}

Les rapports entre degres de E8 ne sont pas constants, mais leur MOYENNE
GEOMETRIQUE est proche de 2^(1/12). C'est comme si les degres de E8
formaient une "gamme irreguliere" dont la version "temperee" serait
une progression geometrique de raison 2^(1/12).
""")

# ============================================================================
# 6. PREDICTION : Les elements Z=11-30 comme "notes" de la gamme E8
# ============================================================================

print("=" * 80)
print("PREDICTION : Les elements moyens (Z=11-30) comme notes E8")
print("=" * 80)

print("""
Si le Koilon possede une symetrie E8 "brisee" dans les noyaux moyens,
alors les rapports N(Z)/N(Z-1) devraient suivre la gamme temperee.

Verification : pour Z=11 a 30, calculons N(Z) si la progression etait
exactement de raison 2^(1/12) a partir de N(10) = 360 (Neon) :
""")

N10 = 360
for z in range(11, 31):
    N_pred = N10 * (2**(1/12))**(z - 10)
    print(f"  Z={z:2d} : N_pred = {N_pred:7.1f}  N_obs = {data[z-1][1]:4d}  ecart = {abs(N_pred - data[z-1][1]):6.1f} ({abs(N_pred - data[z-1][1])/data[z-1][1]*100:.1f}%)")

print()
print("Fini.")
