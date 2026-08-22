#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Vitesse du son dans le Koilon : calcul des limites causales
"""

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# ============================================================================
# 1. PARAMETRES FONDAMENTAUX
# ============================================================================

c = 2.998e8  # m/s
alpha_values = [1e-2, 1e-3, 1e-4, 1e-5]  # c_s^(0) / c
Z = np.arange(1, 201)

# ============================================================================
# 2. FONCTIONS DE CALCUL
# ============================================================================

def P_K(Z, P0=1.0, Z0=1.0):
    """Pression du Koilon en fonction de Z"""
    return P0 * (2**(Z/12)) * ((Z/Z0)**(2/3))

def c_s_ratio(Z, alpha, Z0=1.0):
    """Rapport c_s(Z) / c en fonction de Z et alpha"""
    # c_s(Z) = alpha * c * sqrt(2^(Z/12) * (Z/Z0)^(2/3))
    return alpha * np.sqrt((2**(Z/12)) * ((Z/Z0)**(2/3)))

def find_Z_max(alpha, tol=1e-6):
    """Trouve Z_max tel que c_s(Z_max) = c"""
    Z_test = np.linspace(1, 500, 10000)
    ratios = c_s_ratio(Z_test, alpha)
    # Trouver le premier Z où ratio > 1
    above = np.where(ratios > 1)[0]
    if len(above) > 0:
        return Z_test[above[0]]
    return 500  # Pas de limite trouvee dans la plage

# ============================================================================
# 3. TABLEAU DES LIMITES
# ============================================================================

print("=" * 70)
print("LIMITES CAUSALES : Z_max en fonction de alpha = c_s^(0) / c")
print("=" * 70)
print(f"{'alpha':>10} {'c_s^(0) (m/s)':>15} {'Z_max':>8} {'Element Z_max':>15}")
print("-" * 70)

elements_connus = {
    92: 'Uranium', 118: 'Oganesson', 120: 'Unbinilium',
    137: 'Feynmanium', 173: 'Messierium'
}

for alpha in alpha_values:
    z_max = find_Z_max(alpha)
    cs0 = alpha * c
    # Trouver l'element le plus proche
    elem = elements_connus.get(int(round(z_max)), f'Z={int(round(z_max))}')
    print(f"{alpha:>10.0e} {cs0:>15.2e} {z_max:>8.1f} {elem:>15}")

print()

# ============================================================================
# 4. VISUALISATION DES RAPPORTS c_s(Z)/c
# ============================================================================

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Plot 1 : c_s/c vs Z pour differents alpha
ax1 = axes[0, 0]
colors = ['blue', 'green', 'orange', 'red']
for i, alpha in enumerate(alpha_values):
    ratios = c_s_ratio(Z, alpha)
    ax1.plot(Z, ratios, color=colors[i], linewidth=2, 
             label=f'alpha = {alpha:.0e}')
    # Marquer Z_max
    z_max = find_Z_max(alpha)
    if z_max <= 200:
        ax1.axvline(x=z_max, color=colors[i], linestyle='--', alpha=0.5)

ax1.axhline(y=1.0, color='black', linestyle='-', linewidth=2, label='c_s = c (limite)')
ax1.set_xlabel('Z (nombre atomique)', fontsize=11)
ax1.set_ylabel('c_s(Z) / c', fontsize=11)
ax1.set_title('Vitesse du son normalisee vs Z', fontsize=12)
ax1.set_yscale('log')
ax1.legend(loc='upper left')
ax1.grid(True, alpha=0.3)
ax1.set_xlim(1, 200)

# Plot 2 : Zoom sur Z = 1-120
ax2 = axes[0, 1]
Z_zoom = np.arange(1, 121)
for i, alpha in enumerate(alpha_values):
    ratios = c_s_ratio(Z_zoom, alpha)
    ax2.plot(Z_zoom, ratios, color=colors[i], linewidth=2, 
             label=f'alpha = {alpha:.0e}')

ax2.axhline(y=1.0, color='black', linestyle='-', linewidth=2)
ax2.set_xlabel('Z (nombre atomique)', fontsize=11)
ax2.set_ylabel('c_s(Z) / c', fontsize=11)
ax2.set_title('Zoom : Z = 1-120 (elements connus)', fontsize=12)
ax2.legend(loc='upper left')
ax2.grid(True, alpha=0.3)
ax2.set_xlim(1, 120)

# Plot 3 : Pression P_K(Z) / P_0
ax3 = axes[1, 0]
P_ratio = P_K(Z)
ax3.semilogy(Z, P_ratio, 'b-', linewidth=2)
ax3.axvline(x=92, color='red', linestyle='--', label='Uranium (Z=92)')
ax3.axvline(x=118, color='orange', linestyle='--', label='Oganesson (Z=118)')
ax3.set_xlabel('Z (nombre atomique)', fontsize=11)
ax3.set_ylabel('P_K(Z) / P_0', fontsize=11)
ax3.set_title('Pression du Koilon vs Z (echelle log)', fontsize=12)
ax3.legend()
ax3.grid(True, alpha=0.3)

# Plot 4 : Relation de dispersion omega(k)
ax4 = axes[1, 1]
k = np.linspace(0.1, 20, 500)
k0 = 1.0
omega = 2**(k/k0)  # Relation de dispersion exponentielle
v_phase = omega / k
v_group = np.log(2) / k0 * 2**(k/k0)

ax4.semilogy(k, v_phase, 'b-', linewidth=2, label='v_phase = omega/k')
ax4.semilogy(k, v_group, 'r-', linewidth=2, label='v_groupe = domega/dk')
ax4.axhline(y=1.0, color='black', linestyle='--', label='c (limite causale)')
ax4.set_xlabel('k / k0', fontsize=11)
ax4.set_ylabel('v / c_s^(0)', fontsize=11)
ax4.set_title('Relation de dispersion du Koilon', fontsize=12)
ax4.legend()
ax4.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('vitesse_son_Koilon.png', dpi=150, bbox_inches='tight')
print("Graphique sauvegarde : vitesse_son_Koilon.png")

# ============================================================================
# 5. VERIFICATION NUMERIQUE POUR alpha = 1e-3
# ============================================================================

print()
print("=" * 70)
print("VERIFICATION DETAILLEE : alpha = 1e-3")
print("=" * 70)

alpha = 1e-3
for z_test in [1, 10, 26, 50, 79, 92, 118, 150, 170, 179, 180]:
    ratio = c_s_ratio(z_test, alpha)
    status = "OK" if ratio < 1 else "LIMITE DEPASSEE"
    print(f"  Z={z_test:3d} : c_s/c = {ratio:.4e}  ({status})")

print()

# ============================================================================
# 6. ANALYSE : Le pas 2^(1/12) comme pas spectral
# ============================================================================

print("=" * 70)
print("LE PAS 2^(1/12) COMME PAS SPECTRAL DU KOILON")
print("=" * 70)

print("""
Si la relation de dispersion du Koilon est exponentielle :
    omega(k) = omega_0 * 2^(k/k0)

Alors les modes sont quantifies par :
    k_n = n * k0 / 12
    omega_n = omega_0 * 2^(n/12)

Le pas entre deux modes successifs est exactement 2^(1/12).
La condition causale v_groupe <= c impose :
    k_max = k0 * log_2(1/alpha)

Pour alpha = 1e-3 :
    k_max = k0 * log_2(1000) = k0 * 9.97 ~ 10 k0

Le nombre de modes transmissibles est :
    N_modes = k_max / (k0/12) = 12 * log_2(1/alpha) = 12 * 9.97 ~ 120

Or 120 = Ne120 = nombre de racines positives de E8 !
""")

for alpha in alpha_values:
    n_modes = 12 * np.log2(1/alpha)
    print(f"  alpha = {alpha:.0e} : N_modes = {n_modes:.1f}")

print()
print("=" * 70)
print("CONNEXION E8 : Le Koilon a exactement N_modes = 120 pour alpha ~ 1e-3")
print("=" * 70)

alpha_E8 = 2**(-120/12)
print(f"  Si N_modes = 120, alors alpha = 2^(-10) = {alpha_E8:.4e}")
print(f"  c_s^(0) = alpha * c = {alpha_E8 * c:.2e} m/s")
print()
print("  Cela correspond a un Koilon ou la vitesse du son a Z=1 est")
print(f"  {alpha_E8 * c / 1e3:.1f} km/s, soit ~{1/alpha_E8:.0f} fois plus lent que la lumiere.")
print()

# ============================================================================
# 7. SYNTHESE
# ============================================================================

print("=" * 70)
print("SYNTHESE : La limite causale et la gamme du Koilon")
print("=" * 70)

print(f"""
1. VITESSE DU SON DANS LE KOILON :
   c_s(Z) = c_s^(0) * sqrt(2^(Z/12) * (Z/Z0)^(2/3))
   
2. LIMITE CAUSALE (c_s <= c) :
   Z_max depend de alpha = c_s^(0)/c
   - alpha = 10^-2  -> Z_max ~ 110
   - alpha = 10^-3  -> Z_max ~ 179
   - alpha = 10^-4  -> Z_max ~ 250
   
3. NOMBRE DE MODES TRANSMISSIBLES :
   N_modes = 12 * log_2(1/alpha)
   
4. CONNEXION AVEC E8 :
   Pour N_modes = 120 (racines positives de E8) :
   alpha = 2^(-10) = 9.77e-4 ~ 10^-3
   
   C'est la valeur qui fait que le Koilon peut transmettre exactement
   120 modes = 10 octaves de 12 demi-tons chacune.
   
5. PREDICTION :
   Si alpha = 10^-3 (valeur naturelle), alors Z_max ~ 179.
   Les elements Z > 179 sont INTERDITS par la causalite.
   La limite actuelle (Z=118, Oganesson) est bien en deca.
""")

print("Fini.")
