"""Tests for analytical_models/magnetron_theory/vyas2015.py (Vyas et al. 2015).

Independent references: values printed in the paper (Table III, Sec. II/IV text), Table I measured-tube data, and
the Carter equations (15.22), (15.23), (15.40) which the Vyas equations should agree with.
"""
import csv
import json
import math

import pytest

from conftest import BENCH
from analytical_models.magnetron_theory import vyas2015 as m
from analytical_models.magnetron_theory import carter_ch15e as carter

EX = json.loads((BENCH / "worked_examples" / "ex-vyas2015-10kW.json").read_text())
INP = {k: v["value"] for k, v in EX["inputs"].items()}
EXP = {k: v["value"] for k, v in EX["expected"].items()}
RT = EX["rtol"]
F = INP["frequency"] * 1e9
N = INP["N"]
V = INP["V_anode"] * 1e3
T1 = list(csv.DictReader(open(BENCH / "reference_data" / "tbl-vyas2015-I.csv")))


def test_anode_radius_table_iii():
    """Table III: ra = 7.73 mm."""
    ra = m.anode_radius(F, N, V, INP["v_from_fig2a"])
    assert ra * 1e3 == pytest.approx(EXP["ra"], rel=RT["ra"])


def test_anode_height_table_iii():
    """Table III synthesised h = 11.14 mm."""
    h = m.anode_height(F, N, INP["I_anode"], V, INP["A_from_fig2c"], INP["i_from_fig2d"], INP["v_from_fig2a"])
    assert h * 1e3 == pytest.approx(EXP["h"], rel=RT["h"])


def test_vane_length_table_iii():
    """Table III synthesised lv = 13.5 mm (eq. 9: 0.11 lambda)."""
    g = m.vane_and_strap_geometry(F, N, 7.73e-3)
    assert g.vane_length * 1e3 == pytest.approx(EXP["lv"], rel=RT["lv"])


def test_magnetic_field_needs_n_minus_4_form_of_sigma():
    """B = 1931 G (printed) is reproduced to 0.1 % only with sigma = (N-4)/(N+4); the 0.85-3.83/N form gives ~2016 G."""
    b_n4 = m.magnetic_field_gauss(F, N, m.sigma_ratio(int(N), "n4"), INP["b_from_fig2b"])
    b_lin = m.magnetic_field_gauss(F, N, m.sigma_ratio(int(N), "linear"), INP["b_from_fig2b"])
    assert b_n4 == pytest.approx(EXP["B"], rel=RT["B"])
    assert abs(b_lin - EXP["B"]) / EXP["B"] > 0.03


def test_cathode_radius_only_reproduced_to_ten_percent():
    """Table III rc = 3.40 mm; neither sigma form in eq. 5 gives it exactly (3.31 / 3.60 mm): documented discrepancy."""
    for form in ("n4", "linear"):
        rc = m.cathode_radius(F, N, V, INP["v_from_fig2a"], m.sigma_ratio(int(N), form))
        assert rc * 1e3 == pytest.approx(EXP["rc"], rel=RT["rc"])


def test_efficiency_to_field_ratio_roundtrip_and_paper_number():
    """eta_e = 0.88 -> B/B0 = 4.66 (printed); eq. 7 is inverted exactly by the helper."""
    assert m.b_over_b0_from_efficiency(0.88) == pytest.approx(EXP["B_over_B0"], rel=RT["B_over_B0"])
    for e in (0.3, 0.7, 0.88):
        assert m.electronic_efficiency(m.b_over_b0_from_efficiency(e)) == pytest.approx(e, rel=1e-12)


def test_total_efficiency_split():
    """eq. 6: eta_t = eta_e eta_c, 0.75 / 0.85 = 0.882 ~ 'eta_e = 88 %' printed."""
    assert INP["eta_total"] / INP["eta_circuit"] == pytest.approx(EXP["eta_e"], rel=RT["eta_e"])


def test_b_equals_b_const_times_b0():
    """eq. 1 and eq. 8 together imply B = b * B0 for any frequency, N, sigma."""
    for f, n, s in ((2.45e9, 10, 3 / 7), (5.8e9, 14, 0.5), (0.915e9, 18, 0.6)):
        assert m.magnetic_field_gauss(f, n, s, 4.55) == pytest.approx(4.55 * m.characteristic_field_gauss(f, n, s), rel=1e-12)


def test_b0_matches_carter_15_23():
    """Independent check: Vyas eq. 8 vs Carter eq. 15.23 (SI). They agree to 1.1 %: the exact constant is 21419 G cm
    (2 * 2 pi c / (e/m0)), Vyas prints 21200, i.e. 1.0 % low."""
    f, n, s = 2.45e9, 10, 3 / 7
    ra = 7.7e-3
    w_s = 2 * math.pi * f / (n / 2)
    b0_carter_gauss = carter.characteristic_field(ra, s * ra, w_s) * 1e4
    assert m.characteristic_field_gauss(f, n, s) == pytest.approx(b0_carter_gauss, rel=0.012)


def test_anode_radius_matches_carter_15_146():
    """Independent check: Vyas eq. 2 (constant 6320) vs Carter eq. 15.146 with V0 = V/v (0.5 % rounding of the constant)."""
    v_const = 8.0
    ra_vyas = m.anode_radius(F, int(N), V, v_const)
    ra_carter = carter.anode_radius(V / v_const, 2 * math.pi * F, int(N))
    assert ra_vyas == pytest.approx(ra_carter, rel=0.006)


def test_table_i_v_close_to_carter_threshold_ratio():
    """Table I 'v' vs V_T/V0 = 2 B/B0 - 1 (Carter 15.40), printed data, rows with 2 <= B/B0 <= 8: every row within 18 %,
    median ratio within 3 % of 1.  (Row 2.14 GHz N=16 is +17 %, 3.00 GHz N=12 B/B0=3.7 is -12 %.)  Independent: the two
    quantities come from different sources (measured-tube table vs a first-principles derivation)."""
    ratios = []
    for r in T1:
        x = float(r["B_over_B0"])
        if 2 <= x <= 8:
            ratio = float(r["v"]) / carter.threshold_voltage_ratio(x)
            assert ratio == pytest.approx(1.0, abs=0.18), r
            ratios.append(ratio)
    ratios.sort()
    assert ratios[len(ratios) // 2] == pytest.approx(1.0, abs=0.03)


def test_efficiency_formulas_differ_between_vyas_and_carter():
    """Documented discrepancy: at B/B0 = 4.66 Vyas eq. 7 gives 0.88, Carter eq. 15.49 gives 0.76."""
    assert m.electronic_efficiency(4.66) == pytest.approx(0.88, abs=0.005)
    assert carter.electronic_efficiency(4.66) == pytest.approx(0.76, abs=0.005)


def test_pic_efficiency_consistent():
    """Sec. IV: P = 10.98 kW, Va = 12.7 kV, Ia = 1.21 A -> 71.45 % printed."""
    assert EXP["pic_power"] * 1e3 / (V * EXP["pic_Ia"]) == pytest.approx(EXP["pic_efficiency"], rel=RT["pic_efficiency"])


def test_stated_75_percent_inconsistent_with_printed_dc_point():
    """Printed 12.7 kV x 1.1 A = 13.97 kW input -> 71.6 % for 10 kW output, not the stated 75 % (which gives 12.38 kV)."""
    dc = m.dc_operating_point(10e3, INP["eta_total"], INP["z_dc"] * 1e3)
    assert dc["v"] == pytest.approx(12.38e3, rel=1e-3)
    assert 10e3 / (V * INP["I_anode"]) == pytest.approx(0.716, abs=0.002)


def test_table_iv_loaded_q_from_bandwidth():
    """Table IV: Ql = f0/delta_f: 2476/12 = 206 (simulated), 2445/15 = 163 (measured)."""
    assert m.loaded_q(2476, 12) == pytest.approx(206, rel=0.005)
    assert m.loaded_q(2445, 15) == pytest.approx(163, rel=0.005)


def test_table_iv_circuit_efficiency():
    """eta_c = Ql/Qext: 206/231 = 89.2 % (printed 88.89), 163/184 = 88.6 % (printed 88.5)."""
    assert 100 * m.circuit_efficiency_from_q(206, 231) == pytest.approx(88.89, abs=0.5)
    assert 100 * m.circuit_efficiency_from_q(163, 184) == pytest.approx(88.5, abs=0.3)
