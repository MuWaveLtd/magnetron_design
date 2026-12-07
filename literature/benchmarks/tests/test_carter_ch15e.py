"""Tests for analytical_models/magnetron_theory/carter_ch15e.py (Carter Sec. 15.7, 'Magnetron Design').

Independent references: numbers printed in the worked example (Sec. 15.7.3 text, Tables 15.5/15.6, stored in
benchmarks/worked_examples/ex-carter-15.7.3.json and benchmarks/reference_data/tbl-carter-15.5.csv), closed-form
limiting cases and consistency between different source equations.
"""
import csv
import json
import math
import pathlib

import pytest

from conftest import BENCH, REPO  # noqa: F401  (conftest puts the repo root on sys.path)
from analytical_models.magnetron_theory import carter_ch15e as m

EX = json.loads((BENCH / "worked_examples" / "ex-carter-15.7.3.json").read_text())
INP = {k: v["value"] for k, v in EX["inputs"].items()}
EXP = {k: v["value"] for k, v in EX["expected"].items()}
RT = EX["rtol"]
T155 = list(csv.DictReader(open(BENCH / "reference_data" / "tbl-carter-15.5.csv")))


def case(n=14, **over):
    kw = dict(
        eta_circuit=INP["eta_circuit"], va_over_vt=INP["va_over_vt"], slater_r_prime=INP["slater_r_prime"],
        l_a_over_lambda=INP["l_a_over_lambda"], vane_thickness=INP["vane_thickness"], l_th=INP["l_th"],
        t_r=INP["t_r"], return_fraction=INP["return_fraction"], kappa=INP["kappa"],
    )
    kw.update(over)
    return m.design_from_specs(INP["frequency"], INP["p_out"], INP["eta_overall_effective"], INP["z_dc"], n, **kw)


# ---- worked example: step by step --------------------------------------------------------------------------
def test_step_i_dc_point():
    """Worked example step i: 44.0 kV and 15.2 A (printed)."""
    dc = m.dc_operating_point(INP["p_out"], INP["eta_overall_effective"], INP["z_dc"])
    assert dc["v_a"] == pytest.approx(EXP["v_a"], rel=RT["v_a"])
    assert dc["i_a"] == pytest.approx(EXP["i_a"], rel=RT["i_a"])


def test_step_i_stated_80_percent_is_inconsistent():
    """The printed 80 % efficiency would give 42.6 kV / 14.7 A, not the printed 44.0 kV / 15.2 A (source erratum)."""
    dc = m.dc_operating_point(INP["p_out"], INP["eta_overall_stated"], INP["z_dc"])
    assert abs(dc["v_a"] - EXP["v_a"]) / EXP["v_a"] > 0.02


def test_step_ii_iii_normalised_field_and_voltages():
    """Steps ii-iii: Bz/B0 = 6.5, VT/V0 = 12.0, V0 = 3.7 kV, cut-off 155 kV from the printed 75 % overall, 90 % circuit."""
    d = case()
    assert d.b_over_b0_design == pytest.approx(EXP["b_over_b0_design"], rel=RT["b_over_b0_design"])
    assert d.vt_over_v0 == pytest.approx(EXP["vt_over_v0_design"], rel=RT["vt_over_v0_design"])
    assert d.v0 == pytest.approx(EXP["v0"], rel=RT["v0"])
    assert d.v_cutoff == pytest.approx(EXP["v_cutoff"], rel=RT["v_cutoff"])


def test_step_iv_geometry_and_thermal_n14():
    """Step iv, N_v = 14: ra 44.0, rc 31.3 mm, R' ~ 2, Jc 0.59 A/cm^2, Tv 764 K, pitch ~20 mm (Table 15.5 / text)."""
    d = case(14)
    assert d.r_a == pytest.approx(EXP["r_a_n14"], rel=RT["r_a_n14"])
    assert d.r_c == pytest.approx(EXP["r_c_n14"], rel=RT["r_c_n14"])
    assert d.slater_factor == pytest.approx(EXP["slater_factor"], abs=1e-9)
    assert d.j_cathode == pytest.approx(EXP["j_c_n14"], rel=RT["j_c_n14"])
    assert d.t_vane_tip == pytest.approx(EXP["t_v_n14"], rel=RT["t_v_n14"])
    assert d.pitch == pytest.approx(EXP["pitch"], rel=RT["pitch"])


def test_step_v_field_and_cyclotron_ratio():
    """Step v: B0 = 0.019 T, Bz = 0.121 T, wc/w = 3.7 (printed, 2-3 s.f.)."""
    d = case(14)
    assert d.b0 == pytest.approx(EXP["b0"], rel=RT["b0"])
    assert d.b_z == pytest.approx(EXP["b_z"], rel=RT["b_z"])
    assert d.omega_c_over_omega == pytest.approx(EXP["omega_c_over_omega"], rel=RT["omega_c_over_omega"])


def test_step_v_field_at_threshold_from_book_geometry():
    """Bz from Va = VT with the book's printed ra = 44.0, rc = 31.3 mm gives Table 15.6 'calculated' Bz/B0 = 6.4,
    VT/V0 = 11.9, Bz = 0.121 T (a more precise route than the design value 6.5)."""
    w_s = m.omega_s_pi_mode(2 * math.pi * 915e6, 14)
    ra, rc, va = 44.0e-3, 31.3e-3, 44.0e3
    v0, b0 = m.characteristic_voltage(ra, w_s), m.characteristic_field(ra, rc, w_s)
    assert va / v0 == pytest.approx(11.9, abs=0.1)
    assert m.field_for_threshold(va, ra, rc, w_s) / b0 == pytest.approx(6.4, abs=0.05)
    assert m.field_for_threshold(va, ra, rc, w_s) == pytest.approx(0.121, rel=0.01)


def test_step_vi_pi_minus_1_threshold():
    """Step vi: pi-1 (n = 6) threshold voltage 50.6 kV, 'comfortably above' the working voltage."""
    d = case(14)
    assert d.v_threshold_pi_minus_1 == pytest.approx(EXP["v_threshold_pi_minus_1"], rel=RT["v_threshold_pi_minus_1"])
    assert d.v_threshold_pi_minus_1 > 1.1 * d.v_a


# ---- Table 15.5 -------------------------------------------------------------------------------------------------
def test_table_15_5_all_vane_numbers():
    """Whole of Table 15.5 (N_v = 8..24) against the printed table columns."""
    designs = m.vane_number_table(INP["frequency"], INP["p_out"], INP["eta_overall_effective"], INP["z_dc"])
    assert [d.n_vanes for d in designs] == [int(r["n_vanes"]) for r in T155]
    for d, row in zip(designs, T155):
        assert d.r_a * 1e3 == pytest.approx(float(row["r_a_mm"]), rel=RT["table_15_5_ra"])
        assert d.r_c * 1e3 == pytest.approx(float(row["r_c_mm"]), rel=RT["table_15_5_rc"])
        assert d.j_cathode / 1e4 == pytest.approx(float(row["j_c_A_per_cm2"]), rel=RT["table_15_5_jc"])
        assert d.t_vane_tip == pytest.approx(float(row["t_v_K"]), rel=RT["table_15_5_tv"])


def test_vane_number_selection_is_14():
    """Text: smallest N_v keeping the vane tips below 773 K is the 14-vane anode (Table 15.5: 12 -> 842 K, 14 -> 764 K)."""
    designs = m.vane_number_table(INP["frequency"], INP["p_out"], INP["eta_overall_effective"], INP["z_dc"])
    assert m.minimum_vane_number(designs).n_vanes == 14


def test_table_15_5_with_book_rounding_of_v0():
    """Using V0 = 3.715 kV (the value the printed ra column implies) tightens ra and rc to ~0.3 %."""
    for n, row in zip(range(8, 26, 2), T155):
        d = case(n, v0_override=3715.0)
        assert d.r_a * 1e3 == pytest.approx(float(row["r_a_mm"]), rel=0.004)
        assert d.r_c * 1e3 == pytest.approx(float(row["r_c_mm"]), rel=0.006)


# ---- limiting cases / cross-equation consistency -----------------------------------------------------------
def test_dimensionless_voltage_is_half_va_over_v0():
    """(15.143) with (15.22): v = Va / (2 V0) identically."""
    ra, ws, va = 0.044, 8.2e8, 44e3
    assert m.norm_voltage(va, ra, ws) == pytest.approx(va / (2 * m.characteristic_voltage(ra, ws)), rel=1e-12)


def test_dimensionless_field_is_cyclotron_ratio():
    """(15.144): b = eta Bz/omega_s = omega_c/omega_s, and = 2 (Bz/B0)/(1 - rc^2/ra^2) via (15.23)."""
    ra, rc, ws, bz = 0.044, 0.0313, 8.2e8, 0.12
    b = m.norm_field(bz, ws)
    assert b == pytest.approx(m.cyclotron_to_operating_frequency(bz, ws), rel=1e-12)
    assert b == pytest.approx(2 * (bz / m.characteristic_field(ra, rc, ws)) / (1 - (rc / ra) ** 2), rel=1e-12)


def test_dimensionless_current_is_dimensionless_and_scales_cubically():
    """(15.145): i is invariant under geometric scaling at fixed I/(ra^3 omega_s^3): doubling ra*omega_s with I x 8."""
    i1 = m.norm_current(10.0, 0.04, 1e9)
    i2 = m.norm_current(80.0, 0.08, 1e9)
    assert i2 == pytest.approx(i1, rel=1e-12)


def test_anode_radius_inverts_characteristic_voltage():
    """(15.146) vs (15.22) with omega_s = 2 omega/N_v: V0(ra(V0)) = V0."""
    w = 2 * math.pi * 5.8e9
    for n in (8, 12, 18):
        ra = m.anode_radius(2500.0, w, n)
        assert m.characteristic_voltage(ra, m.omega_s_pi_mode(w, n)) == pytest.approx(2500.0, rel=1e-12)


def test_anode_radius_hand_value_915mhz():
    """Hand value: 14 vanes, V0 = 3.7 kV, 915 MHz -> ra = 43.9 mm (book prints 44.0 mm, Table 15.5)."""
    assert m.anode_radius(3700.0, 2 * math.pi * 915e6, 14) == pytest.approx(0.0439, rel=0.002)


def test_planar_hub_depth_inverts_cutoff_relation():
    """(15.150) is the root of (15.149) on d/h in [0,1]; d/h = 1 at Va = V_H, 0 at Va = 0."""
    for r in (0.0, 0.1, 0.284, 0.7, 1.0):
        assert m.planar_cutoff_relation(m.planar_hub_depth(r)) == pytest.approx(r, abs=1e-12)
    assert m.planar_hub_depth(1.0) == 1.0


def test_slater_ratio_two_routes_agree():
    """(15.151) equals (15.148) evaluated with d/h from (15.150)."""
    h, p, r = 5e-3, 3e-3, 0.3
    d = h * m.planar_hub_depth(r)
    assert m.slater_ratio_planar(h / p, r) == pytest.approx(m.slater_ratio_planar_definition(d, h, p), rel=1e-12)


def test_planar_field_ratio_exponential_approximation():
    """(15.147): exp form within 2 % of the sinh ratio for d/p > 2 (stated validity), > 10 % off at small d/p."""
    h_over_p, d_over_p = 3.0, 2.2
    ex = m.planar_field_ratio(d_over_p, h_over_p, exact=True)
    ap = m.planar_field_ratio(d_over_p, h_over_p, exact=False)
    assert ap == pytest.approx(ex, rel=0.02)
    assert abs(m.planar_field_ratio(0.3, 1.0, False) / m.planar_field_ratio(0.3, 1.0, True) - 1) > 0.1


def test_modified_slater_factor_equals_planar_with_circular_equivalents():
    """(15.154) must equal (15.151) with h, p from (15.152)-(15.153); also sign: positive for rc < ra."""
    n, ra, rc, r = 14, 0.044, 0.0313, 0.284
    pe = m.planar_equivalents(ra, rc, n)
    assert m.modified_slater_factor(n, ra, rc, r) == pytest.approx(m.slater_ratio_planar(pe["h"] / pe["p"], r), rel=1e-12)
    assert m.modified_slater_factor(n, ra, rc, r) > 0


def test_slater_factor_limits():
    """R' -> 0 as rc -> ra (no gap to the anode), R' = N_v sqrt(1-Va/VH) as rc -> 0, R' -> 0 as Va -> V_H."""
    assert m.modified_slater_factor(14, 0.04, 0.04, 0.3) == 0.0
    assert m.modified_slater_factor(14, 0.04, 0.0, 0.3) == pytest.approx(14 * math.sqrt(0.7), rel=1e-12)
    assert m.modified_slater_factor(14, 0.04, 0.02, 1.0) == 0.0


def test_cathode_radius_inversion_roundtrip():
    r_c = m.cathode_radius_for_slater(14, 0.044, 44 / 155, 2.0)
    assert m.modified_slater_factor(14, 0.044, r_c, 44 / 155) == pytest.approx(2.0, rel=1e-12)
    with pytest.raises(ValueError):
        m.cathode_radius_for_slater(2, 0.044, 0.3, 2.0)


def test_electronic_efficiency_roundtrip_and_limits():
    """(15.49) inverse; eta_e = 0 at Bz/B0 = 1.5 (VT = 2 V0), -> 1 as Bz/B0 -> infinity."""
    assert m.electronic_efficiency(1.5) == 0.0
    assert m.electronic_efficiency(1e6) == pytest.approx(1.0, abs=1e-5)
    for e in (0.2, 0.75, 0.8333333333):
        assert m.electronic_efficiency(m.b_ratio_from_electronic_efficiency(e)) == pytest.approx(e, rel=1e-9)
    assert m.b_ratio_from_electronic_efficiency(0.75 / 0.9) == pytest.approx(6.5, rel=1e-9)


def test_vane_tip_temperature_hand_calc():
    """(15.155)-(15.156) hand calc, N = 14: Pa = 166.7 kW, Av = 14*12 mm*52.4 mm, Lth = 10 mm -> ~765 K (Table 15.5: 764)."""
    pa = m.anode_dissipation(666.667e3, 500e3)
    av = m.vane_area(14, 0.012, 0.0524)
    assert m.vane_tip_temperature(pa, 0.010, av, 293.0) == pytest.approx(764.0, rel=0.003)
    assert m.vane_tip_temperature(0.0, 0.010, av, 293.0) == 293.0


def test_cathode_current_density_four_times_anode_current():
    """75 % return -> Ic = 4 Ia; Jc = 4 Ia/(2 pi rc La)."""
    assert m.cathode_current_density(15.2, 0.0313, 0.0524, 0.75) == pytest.approx(4 * 15.2 / (2 * math.pi * 0.0313 * 0.0524))


def test_geometric_scaling_vane_tip_temperature_rise():
    """Similarity inference: scaling the case study 915 MHz -> 5.8 GHz at fixed N_v multiplies the vane-tip
    temperature rise by f ratio (checked by re-running the full procedure with the same V, I, Z)."""
    f2 = 5.8e9
    d1 = case(14)
    d2 = m.design_from_specs(f2, INP["p_out"], INP["eta_overall_effective"], INP["z_dc"], 14,
                             vane_thickness=INP["vane_thickness"] * 915e6 / f2, l_th=INP["l_th"] * 915e6 / f2)
    s = f2 / 915e6
    assert (d2.t_vane_tip - 293.0) / (d1.t_vane_tip - 293.0) == pytest.approx(s, rel=1e-9)
    assert d2.r_a == pytest.approx(d1.r_a / s, rel=1e-9)
    assert d2.b_z == pytest.approx(d1.b_z * s, rel=1e-9)
    assert d2.j_cathode == pytest.approx(d1.j_cathode * s ** 2, rel=1e-9)
    f = m.geometric_scaling_factors(915e6, f2)
    assert f["cathode_current_density"] == pytest.approx(s ** 2)
