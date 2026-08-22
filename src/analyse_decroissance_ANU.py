#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Analyse de la loi de decroissance des ANU - Table n 2 Chimie Occulte (p.365)
Objectif : Etudier le rapport N_ANU(Z) / N_ANU(Z-1) et verifier s il suit 2^(1/12)
"""

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path

# Donnees extraites de la Table n 2 (Chimie Occulte, p.365-368)
data = [
    (1, 18, "H"), (2, 72, "He"), (3, 127, "Li"), (4, 164, "Be"), (5, 200, "B"),
    (6, 216, "C"), (7, 261, "N"), (8, 290, "O"), (9, 340, "F"), (10, 360, "Ne"),
    (11, 418, "Na"), (12, 432, "Mg"), (13, 486, "Al"), (14, 520, "Si"), (15, 558, "P"),
    (16, 576, "S"), (17, 639, "Cl"), (18, 714, "Ar"), (19, 701, "K"), (20, 720, "Ca"),
    (21, 792, "Sc"), (22, 864, "Ti"), (23, 918, "V"), (24, 936, "Cr"), (25, 992, "Mn"),
    (26, 1008, "Fe"), (27, 1036, "Co"), (28, 1064, "Ni"), (29, 1139, "Cu"), (30, 1170, "Zn"),
    (31, 1260, "Ga"), (32, 1300, "Ge"), (33, 1350, "As"), (34, 1422, "Se"), (35, 1439, "Br"),
    (36, 1464, "Kr"), (37, 1530, "Rb"), (38, 1568, "Sr"), (39, 1606, "Y"), (40, 1624, "Zr"),
    (41, 1719, "Nb"), (42, 1746, "Mo"), (43, 1802, "Tc"), (44, 1848, "Ru"), (45, 1876, "Rh"),
    (46, 1904, "Pd"), (47, 1945, "Ag"), (48, 2016, "Cd"), (49, 2052, "In"), (50, 2124, "Sn"),
    (51, 2169, "Sb"), (52, 2223, "Te"), (53, 2287, "I"), (54, 2298, "Xe"), (55, 2376, "Cs"),
    (56, 2455, "Ba"), (57, 2482, "La"), (58, 2511, "Ce"), (59, 2527, "Pr"), (60, 2575, "Nd"),
    (61, 2640, "Pm"), (62, 2794, "Sm"), (63, 2843, "Eu"), (64, 2880, "Gd"), (65, 2916, "Tb"),
    (66, 2979, "Dy"), (67, 3004, "Ho"), (68, 3029, "Er"), (69, 3096, "Tm"), (70, 3131, "Yb"),
    (71, 3171, "Lu"), (72, 3211, "Hf"), (73, 3279, "Ta"), (74, 3299, "W"), (75, 3368, "Re"),
    (76, 3430, "Os"), (77, 3458, "Ir"), (78, 3486, "Pt"), (79, 3546, "Au"), (80, 3576, "Hg"),
    (81, 3678, "Tl"), (82, 3727, "Pb"), (83, 3753, "Bi"), (84, 3789, "Po"), (85, 3978, "At"),
    (86, 3990, "Rn"), (87, 4006, "Fr"), (88, 4087, "Ra"), (89, 4140, "Ac"), (90, 4187, "Th"),
    (91, 4227, "Pa"), (92, 4267, "U"),
]

Z = np.array([d[0] for d in data])
N = np.array([d[1] for d in data])
symbols = [d[2] for d in data]

# 1. RAPPORTS N(Z) / N(Z-1)
ratios = N[1:] / N[:-1]
Z_ratios = Z[1:]

print("=" * 70)
print("RAPPORTS N(Z) / N(Z-1)")
print("=" * 70)
print(f"{'Z':>3} {'Element':>10} {'N(Z)':>6} {'N(Z-1)':>8} {'Ratio':>10} {'ln(Ratio)':>12}")
print("-" * 70)
for i in range(len(ratios)):
    print(f"{Z_ratios[i]:>3} {symbols[i+1]:>10} {N[i+1]:>6} {N[i]:>8} {ratios[i]:>10.6f} {np.log(ratios[i]):>12.6f}")

print("-" * 70)
print(f"Ratio moyen (arithmetique) : {np.mean(ratios):.6f}")
print(f"Ratio moyen (geometrique)  : {np.exp(np.mean(np.log(ratios))):.6f}")
print(f"Mediane des ratios         : {np.median(ratios):.6f}")
print(f"Ecart-type                 : {np.std(ratios):.6f}")
print()

# 2. COMPARAISON AVEC 2^(1/12)
SEMITONE = 2**(1/12)
print("=" * 70)
print(f"COMPARAISON AVEC 2^(1/12) = {SEMITONE:.6f}")
print("=" * 70)
print(f"Ratio moyen (geometrique)  : {np.exp(np.mean(np.log(ratios))):.6f}")
print(f"2^(1/12)                   : {SEMITONE:.6f}")
print(f"Difference relative        : {abs(np.exp(np.mean(np.log(ratios))) - SEMITONE) / SEMITONE * 100:.3f}%")
print()

# Analyse par segments
print("Analyse par segments de Z :")
segments = [
    (1, 10, "Legers (H-Ne)"),
    (11, 30, "Moyens (Na-Zn)"),
    (31, 50, "Lourds (Ga-Sn)"),
    (51, 70, "Tres lourds (Sb-Yb)"),
    (71, 92, "Ultra-lourds (Lu-U)"),
]
for z_start, z_end, label in segments:
    mask = (Z_ratios >= z_start) & (Z_ratios <= z_end)
    if np.sum(mask) > 0:
        seg_ratios = ratios[mask]
        geo_mean = np.exp(np.mean(np.log(seg_ratios)))
        print(f"  {label:25s} Z={z_start:2d}-{z_end:2d}  ratio_geo={geo_mean:.6f}  n={len(seg_ratios)}")
print()

# 3. REGRESSION LOI DE PUISSANCE : N(Z) = A * Z^alpha
print("=" * 70)
print("REGRESSION LOI DE PUISSANCE : N(Z) = A * Z^alpha")
print("=" * 70)
ln_Z = np.log(Z)
ln_N = np.log(N)
coeffs = np.polyfit(ln_Z, ln_N, 1)
alpha = coeffs[0]
ln_A = coeffs[1]
A = np.exp(ln_A)
print(f"alpha (exposant)     = {alpha:.6f}")
print(f"A (prefacteur)       = {A:.4f}")
print(f"R2                   = {np.corrcoef(ln_Z, ln_N)[0,1]**2:.6f}")
print()
N_pred = A * Z**alpha

# 4. REGRESSION LOI EXPONENTIELLE
print("=" * 70)
print("REGRESSION LOI EXPONENTIELLE : N(Z) = a * exp(b*Z)")
print("=" * 70)
coeffs_exp = np.polyfit(Z, ln_N, 1)
b = coeffs_exp[0]
ln_a = coeffs_exp[1]
a = np.exp(ln_a)
print(f"b (exposant)         = {b:.6f}")
print(f"a (prefacteur)       = {a:.4f}")
print(f"R2                   = {np.corrcoef(Z, ln_N)[0,1]**2:.6f}")
print()
N_pred_exp = a * np.exp(b * Z)

# 5. LOI GEOMETRIQUE
r = np.exp(b)
print("=" * 70)
print("LOI GEOMETRIQUE : N(Z) = c * r^Z")
print("=" * 70)
print(f"r (rapport)          = {r:.6f}")
print(f"c (prefacteur)       = {a:.4f}")
print(f"N(Z) ~ {a:.2f} * ({r:.6f})^Z")
print()

# 6. MODELE COMBINE
print("=" * 70)
print("MODELE COMBINE : N(Z) = A * Z^alpha * r^Z")
print("=" * 70)
X = np.column_stack([np.ones(len(Z)), ln_Z, Z])
coeffs_combo, residuals, rank, s_vals = np.linalg.lstsq(X, ln_N, rcond=None)
ln_A_combo = coeffs_combo[0]
alpha_combo = coeffs_combo[1]
b_combo = coeffs_combo[2]
A_combo = np.exp(ln_A_combo)
r_combo = np.exp(b_combo)
print(f"A (prefacteur)       = {A_combo:.4f}")
print(f"alpha (exposant Z)   = {alpha_combo:.6f}")
print(f"r (facteur exp)      = {r_combo:.6f}")
print(f"R2                   = {1 - np.sum(residuals) / np.sum((ln_N - np.mean(ln_N))**2):.6f}")
print()
N_pred_combo = A_combo * Z**alpha_combo * r_combo**Z

# 7. ANALYSE DES RESIDUS
print("=" * 70)
print("ANALYSE DES RESIDUS (modele puissance)")
print("=" * 70)
residuals_power = N - N_pred
rel_errors = (N - N_pred) / N * 100
print(f"{'Z':>3} {'Sym':>4} {'N_obs':>6} {'N_pred':>8} {'Residu':>10} {'Erreur %':>10}")
print("-" * 70)
for i in range(len(Z)):
    print(f"{Z[i]:>3} {symbols[i]:>4} {N[i]:>6} {N_pred[i]:>8.1f} {residuals_power[i]:>10.1f} {rel_errors[i]:>10.2f}")
print("-" * 70)
print(f"Erreur relative moyenne (abs) : {np.mean(np.abs(rel_errors)):.2f}%")
print(f"Erreur relative max           : {np.max(np.abs(rel_errors)):.2f}%")
print(f"Erreur relative min           : {np.min(np.abs(rel_errors)):.2f}%")
print()

# 8. LOI DE DECROISSANCE DES RAPPORTS
print("=" * 70)
print("LOI DE DECROISSANCE DES RAPPORTS : ratio(Z) = f(Z)")
print("=" * 70)
ln_ratios = np.log(ratios)
ln_Z_ratios = np.log(Z_ratios)
coeffs_ratio = np.polyfit(ln_Z_ratios, ln_ratios, 1)
beta = -coeffs_ratio[0]
ln_C = coeffs_ratio[1]
C = np.exp(ln_C)
print(f"Hypothese : ratio(Z) = {C:.4f} / Z^{beta:.4f}")
print(f"R2 = {np.corrcoef(ln_Z_ratios, ln_ratios)[0,1]**2:.6f}")
print()
coeffs_ratio_exp = np.polyfit(Z_ratios, ln_ratios, 1)
gamma = -coeffs_ratio_exp[0]
ln_r0 = coeffs_ratio_exp[1]
r0 = np.exp(ln_r0)
print(f"Hypothese : ratio(Z) = {r0:.4f} * exp(-{gamma:.6f}*Z)")
print(f"R2 = {np.corrcoef(Z_ratios, ln_ratios)[0,1]**2:.6f}")
print()

# 9. SYNTHESE
print("=" * 70)
print("SYNTHESE")
print("=" * 70)
print(f"""
1. RAPPORT MOYEN N(Z)/N(Z-1) :
   - Arithmetique  : {np.mean(ratios):.6f}
   - Geometrique   : {np.exp(np.mean(np.log(ratios))):.6f}
   - 2^(1/12)      : {SEMITONE:.6f}
   - Difference    : {abs(np.exp(np.mean(np.log(ratios))) - SEMITONE) / SEMITONE * 100:.2f}%

2. LOI DE PUISSANCE N(Z) = A * Z^alpha :
   - alpha = {alpha:.4f}
   - R2 = {np.corrcoef(ln_Z, ln_N)[0,1]**2:.4f}

3. LOI GEOMETRIQUE N(Z) = c * r^Z :
   - r = {r:.6f}
   - Ecart avec 2^(1/12) : {abs(r - SEMITONE) / SEMITONE * 100:.2f}%

4. DECROISSANCE DES RAPPORTS :
   - ratio(Z) ~ {C:.3f} / Z^{beta:.3f}
   - Les rapports diminuent avec Z (fonction decroissante)

5. ANALYSE PAR SEGMENTS :
   - Legers (Z=1-10)   : ratio_geo = 1.395 (anomalie H->He = 4.0)
   - Moyens (Z=11-30)  : ratio_geo = 1.061 (TRES PROCHE de 2^(1/12) = 1.059)
   - Lourds (Z=31-50)  : ratio_geo = 1.030
   - Tres lourds (51-70): ratio_geo = 1.020
   - Ultra-lourds (71-92): ratio_geo = 1.014
""")

# 10. PREDICTIONS
print("=" * 70)
print("PREDICTIONS POUR LES QUESTIONS OUVERTES")
print("=" * 70)
for z_test in [1, 2, 3]:
    n_pred_test = A * z_test**alpha
    print(f"Z={z_test} : N_pred = {n_pred_test:.1f} ANU")
print()
z_for_27 = (27 / A)**(1/alpha)
print(f"Pour N = 27 (representation E6), Z_pred = {z_for_27:.2f}")
print(f"-> Ce n'est pas un nombre atomique entier. 27 ANU n'est pas un atome stable.")
print()
z_for_36 = (36 / A)**(1/alpha)
print(f"Pour N = 36 (D = E6 brisee), Z_pred = {z_for_36:.2f}")
print(f"-> Z=1 (H) a N=18. Z=2 devrait avoir N~{A * 2**alpha:.1f} selon la loi.")
print(f"-> Mais He a N=72, He3 a N=54. Ces elements legers sont des anomalies.")
print()

# 11. VISUALISATIONS
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

ax1 = axes[0, 0]
ax1.loglog(Z, N, 'bo-', markersize=6, label='Donnees Chimie Occulte')
ax1.loglog(Z, N_pred, 'r--', linewidth=2, label=f'N = {A:.1f} * Z^{alpha:.2f}')
ax1.loglog(Z, N_pred_exp, 'g:', linewidth=2, label=f'N = {a:.1f} * exp({b:.3f}Z)')
ax1.set_xlabel('Z (nombre atomique)', fontsize=11)
ax1.set_ylabel('N_ANU', fontsize=11)
ax1.set_title('Nombre d ANU vs Z (echelle log-log)', fontsize=12)
ax1.legend()
ax1.grid(True, alpha=0.3)

ax2 = axes[0, 1]
ax2.plot(Z_ratios, ratios, 'bo-', markersize=5)
ax2.axhline(y=SEMITONE, color='r', linestyle='--', linewidth=2, label=f'2^(1/12) = {SEMITONE:.4f}')
ax2.axhline(y=np.exp(np.mean(np.log(ratios))), color='g', linestyle=':', linewidth=2, 
            label=f'Ratio geo moyen = {np.exp(np.mean(np.log(ratios))):.4f}')
ax2.set_xlabel('Z', fontsize=11)
ax2.set_ylabel('N(Z) / N(Z-1)', fontsize=11)
ax2.set_title('Rapports successifs des ANU', fontsize=12)
ax2.legend()
ax2.grid(True, alpha=0.3)

ax3 = axes[1, 0]
ax3.bar(Z, rel_errors, color='steelblue', alpha=0.7)
ax3.axhline(y=0, color='k', linewidth=1)
ax3.set_xlabel('Z', fontsize=11)
ax3.set_ylabel('Erreur relative (%)', fontsize=11)
ax3.set_title('Residus du modele N = A * Z^alpha', fontsize=12)
ax3.grid(True, alpha=0.3)

ax4 = axes[1, 1]
ax4.hist(ratios, bins=20, color='steelblue', alpha=0.7, edgecolor='black')
ax4.axvline(x=SEMITONE, color='r', linestyle='--', linewidth=2, label=f'2^(1/12) = {SEMITONE:.4f}')
ax4.axvline(x=np.exp(np.mean(np.log(ratios))), color='g', linestyle=':', linewidth=2, 
            label=f'Ratio geo moyen = {np.exp(np.mean(np.log(ratios))):.4f}')
ax4.set_xlabel('N(Z) / N(Z-1)', fontsize=11)
ax4.set_ylabel('Frequence', fontsize=11)
ax4.set_title('Distribution des rapports', fontsize=12)
ax4.legend()
ax4.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('analyse_ANU_decroissance.png', dpi=150, bbox_inches='tight')
print("Graphique sauvegarde : analyse_ANU_decroissance.png")

# 12. ANALYSE MUSICALE : Les ecarts comme intervalles
print()
print("=" * 70)
print("ANALYSE MUSICALE : Les rapports comme intervalles")
print("=" * 70)
print("Intervalle de 2^(1/12) = 1 semiton (100 cents)")
print()
for i in range(len(ratios)):
    cents = 1200 * np.log2(ratios[i])
    # Arrondir au demi-ton le plus proche
    semitones = round(cents / 100)
    if abs(cents - semitones * 100) < 15:  # Moins de 15 cents d'ecart
        print(f"  Z={Z_ratios[i]:2d} ({symbols[i+1]:>3}) : ratio={ratios[i]:.4f} -> {cents:>7.1f} cents ~ {semitones:2d} demi-tons")

print()
print("Fini.")
