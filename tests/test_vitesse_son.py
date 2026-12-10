#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tests unitaires pour le calcul de la vitesse du son dans le Koilon
"""

import numpy as np


def test_causality_limit():
    """B6 : Verifier que Z_max ~ 179 pour alpha = 1e-3"""
    c = 2.998e8
    alpha = 1e-3

    def c_s_ratio(Z, alpha, Z0=1.0):
        return alpha * np.sqrt((2**(Z/12)) * ((Z/Z0)**(2/3)))

    def find_Z_max(alpha, tol=1e-6):
        Z_test = np.linspace(1, 500, 10000)
        ratios = c_s_ratio(Z_test, alpha)
        above = np.where(ratios > 1)[0]
        if len(above) > 0:
            return Z_test[above[0]]
        return 500

    z_max = find_Z_max(alpha)
    print(f"  alpha = {alpha:.0e} -> Z_max = {z_max:.1f}")
    assert 170 < z_max < 190, f"Z_max attendu ~179, obtenu {z_max:.1f}"


def test_E8_mode_count():
    """B7 : Verifier que N_modes = 120 pour alpha = 2^(-10)"""
    alpha_E8 = 2**(-120/12)  # = 2^(-10)
    n_modes = 12 * np.log2(1/alpha_E8)
    print(f"  alpha_E8 = 2^(-10) = {alpha_E8:.4e}")
    print(f"  N_modes  = {n_modes:.1f}")
    assert abs(n_modes - 120) < 0.1, f"N_modes doit etre 120, obtenu {n_modes:.2f}"


def test_causality_monotonic():
    """B8 : c_s(Z) doit etre une fonction croissante de Z"""
    alpha = 1e-3
    Z_vals = np.arange(1, 200)
    c_s = alpha * np.sqrt((2**(Z_vals/12)) * (Z_vals**(2/3)))
    diffs = np.diff(c_s)
    assert np.all(diffs > 0), "c_s(Z) doit etre strictement croissante"
    print(f"  c_s(Z=1)   = {c_s[0]:.4e}")
    print(f"  c_s(Z=92)  = {c_s[91]:.4e}")
    print(f"  c_s(Z=118) = {c_s[117]:.4e}")
    print(f"  c_s(Z=179) = {c_s[178]:.4e}")


def test_pressure_formula():
    """B9 : Verifier la formule de pression P_K(Z)"""
    P0 = 1.0
    Z0 = 1.0
    Z = np.arange(1, 201)
    P = P0 * (2**(Z/12)) * ((Z/Z0)**(2/3))

    # Verifier la croissance
    diffs = np.diff(P)
    assert np.all(diffs > 0), "P_K(Z) doit etre croissante"

    # Verifier quelques valeurs de reference
    assert P[0] > 0, "P_K(1) doit etre positive"
    assert P[91] > P[0], "P_K(92) > P_K(1)"
    print(f"  P_K(1)   = {P[0]:.4f}")
    print(f"  P_K(92)  = {P[91]:.4f}")
    print(f"  P_K(118) = {P[117]:.4f}")
    print(f"  P_K(179) = {P[178]:.4f}")


def test_dispersion_relation():
    """B10 : Relation de dispersion omega(k) = omega_0 * 2^(k/k0)

    Correctif 2026-12-03 (cause d'ingénierie) : pour omega = 2^(k/k0),
    v_groupe/v_phase = ln(2)·k/k0 — l'inégalité v_groupe >= v_phase
    n'est vraie que pour k >= k0/ln(2) ≈ 1,443. L'assertion
    universelle était mathématiquement fausse ; le test vérifie
    désormais l'identité exacte et le domaine réel de l'inégalité.
    """
    k = np.linspace(0.1, 20, 500)
    k0 = 1.0
    omega = 2**(k/k0)
    v_phase = omega / k
    v_group = np.log(2) / k0 * 2**(k/k0)

    # Identité exacte de la dispersion exponentielle
    assert np.allclose(v_group, np.log(2) * (k / k0) * v_phase), \
        "v_groupe = ln(2)·(k/k0)·v_phase"
    # Inégalité v_groupe >= v_phase sur son domaine réel
    seuil = k0 / np.log(2)
    au_dela = k >= seuil
    assert np.all(v_group[au_dela] >= v_phase[au_dela]), \
        f"v_groupe >= v_phase pour k >= k0/ln(2) = {seuil:.4f}"
    assert np.all(v_group[~au_dela] < v_phase[~au_dela]), \
        "v_groupe < v_phase pour k < k0/ln(2) (dispersion anomale)"
    print(f"  v_phase(1)  = {v_phase[0]:.4f}")
    print(f"  v_groupe(1) = {v_group[0]:.4f}")
    print(f"  v_phase(10) = {v_phase[49]:.4f}")
    print(f"  v_groupe(10)= {v_group[49]:.4f}")


if __name__ == "__main__":
    print("=" * 60)
    print("TESTS UNITAIRES — Vitesse du son Koilon")
    print("=" * 60)

    tests = [
        ("B6 : Limite causale Z_max ~ 179", test_causality_limit),
        ("B7 : N_modes = 120 (E8)", test_E8_mode_count),
        ("B8 : Monotonie de c_s(Z)", test_causality_monotonic),
        ("B9 : Formule de pression", test_pressure_formula),
        ("B10 : Relation de dispersion", test_dispersion_relation),
    ]

    passed = 0
    failed = 0
    for name, test_fn in tests:
        print(f"\n▶ {name}")
        try:
            test_fn()
            print(f"  ✅ PASS")
            passed += 1
        except AssertionError as e:
            print(f"  ❌ FAIL : {e}")
            failed += 1
        except Exception as e:
            print(f"  ❌ ERROR : {e}")
            failed += 1

    print("\n" + "=" * 60)
    print(f"RESULTAT : {passed} passés, {failed} échoués")
    print("=" * 60)
