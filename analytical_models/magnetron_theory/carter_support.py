"""Supporting relations from Carter, *Microwave and RF Vacuum Electronic Power Sources* (2018), for the
5.8 GHz CW magnetron power-limit model (unit ``carter_support``).

Pure SI functions (V, A, m, K, W, T, A/m^2 ...). Equation IDs refer to
``literature/extracted/knowledge/equations/carter_support.md``. Functions marked *derived* are not printed in the
book; they combine printed relations with elementary physics and say so in their docstrings.

Sections covered: 1.3.5 (efficiencies), 1.7.1 (dimensionless scaling), 10.5 (cooling limits), 18.2 (thermionic /
field emission), 18.3 (secondary emission), 18.7.1 (vacuum breakdown, Kilpatrick), 19.3 / 19.7.1 (magnetic circuits and
permanent-magnet dipole design), 20.2.2 (DC load of crossed-field tubes).
"""
from __future__ import annotations

import math
from typing import Dict

import numpy as np
from scipy import constants as _sc
from scipy import optimize as _opt

E_CHARGE = _sc.e
M_E = _sc.m_e
K_B = _sc.k
H_PLANCK = _sc.h
EPS0 = _sc.epsilon_0
MU0 = 4e-7 * math.pi  # book uses the pre-2019 exact value (19.1)
C0 = _sc.c
M_H_ATOM = _sc.m_u * 1.00782503223

# ----------------------------------------------------------------------------------------------------------------
# 1.3.5 Power output and efficiency
# ----------------------------------------------------------------------------------------------------------------


def heat_dissipated(p_dc_in: float, p_rf_in: float, p_rf_out: float) -> float:
    """eq-carter-1.14: P_Heat = P_RF,in + P_DC,in - P_RF,out [W] (steady-state energy balance, all powers in W)."""
    return p_rf_in + p_dc_in - p_rf_out


def overall_efficiency(p2: float, p_dc: float, p_rf_in: float = 0.0) -> float:
    """eq-carter-1.15 (1.16 when p_rf_in = 0): eta_O = P2 / (P_DC + P_RF,in); P2 = fundamental RF output [W]."""
    return p2 / (p_dc + p_rf_in)


def power_added_efficiency(p2: float, p_dc: float, p_rf_in: float) -> float:
    """eq-carter-1.17: eta_A = (P2 - P_RF,in) / P_DC."""
    return (p2 - p_rf_in) / p_dc


def rf_efficiency(p2: float, p_stream: float, p_recovered: float = 0.0, p_rf_in: float = 0.0) -> float:
    """eq-carter-1.18: eta_rf = P2 / (P_stream - P_recovered + P_RF,in)."""
    return p2 / (p_stream - p_recovered + p_rf_in)


def electronic_efficiency(p_rf_out_plus_loss: float, p_stream: float) -> float:
    """eq-carter-1.19 / 1.20: eta_e = (P_RF,out + P_loss) / P_stream (power delivered to the circuit field per stream
    power). For a resonant circuit pass P2 + P2,loss as the numerator (1.20)."""
    return p_rf_out_plus_loss / p_stream


def circuit_efficiency(p2: float, p2_loss: float) -> float:
    """eq-carter-1.21: eta_c = P2 / (P2 + P2,loss)."""
    return p2 / (p2 + p2_loss)


def rf_efficiency_product(eta_e: float, eta_c: float) -> float:
    """eq-carter-1.22: eta_rf = eta_e * eta_c (no RF drive, no depressed collector)."""
    return eta_e * eta_c


def max_rf_power_for_heat_limit(heat_limit_w: float, overall_eff: float) -> float:
    """*Derived* from eq-carter-1.14/1.15 for an oscillator (P_RF,in = 0): P_out = eta/(1-eta) * P_heat.
    ``heat_limit_w`` is the heat the cooling system can remove [W]; assumes all dissipation is removed by that circuit."""
    return overall_eff / (1.0 - overall_eff) * heat_limit_w


# ----------------------------------------------------------------------------------------------------------------
# 1.7.1 Dimensionless parameters and scaling
# ----------------------------------------------------------------------------------------------------------------


def buckingham_group_count(n_variables: int, n_dimensions: int) -> int:
    """eq-carter-1.62: i = n - k independent dimensionless groups."""
    return n_variables - n_dimensions


def pi_voltage(v_a: float) -> float:
    """eq-carter-1.65: Pi_2 = e V_a / (m0 c^2) (dimensionless; V_a in V)."""
    return E_CHARGE * v_a / (M_E * C0**2)


def pi_velocity_from_voltage(v_a: float) -> float:
    """eq-carter-1.64 evaluated with the relativistic form of the unknown function Psi of eq-carter-1.66 (*derived*):
    Pi_1 = u0/c = sqrt(1 - 1/(1 + Pi_2)^2). Reduces to sqrt(2 Pi_2) for Pi_2 << 1."""
    p2 = pi_voltage(v_a)
    return math.sqrt(1.0 - 1.0 / (1.0 + p2) ** 2)


def similarity_factors(f_ratio: float) -> Dict[str, float]:
    """*Derived* from dynamic similarity (eq-carter-1.59 .. 1.63): scaling a magnetron geometrically to frequency
    f1 = f_ratio * f0 at fixed anode voltage. Returns multipliers of: lengths (1/f), magnetic flux density (f, since
    omega_c/omega is a Pi group), voltage (1), current (1, because I/(eps0 sqrt(e/m) V^1.5) is a Pi group without a
    length), RF power at fixed efficiency (1), surface power density (f^2, same power through area ~ L^2).
    Surface losses (skin effect, conduction) do not follow similarity and are not included."""
    return {
        "length": 1.0 / f_ratio,
        "magnetic_flux_density": f_ratio,
        "voltage": 1.0,
        "current": 1.0,
        "power": 1.0,
        "power_density": f_ratio**2,
    }


# ----------------------------------------------------------------------------------------------------------------
# 10.5 Cooling (numbers quoted in the text, plus the wall-conduction relation behind the 700 W/cm^2 figure)
# ----------------------------------------------------------------------------------------------------------------

#: eq-carter-10.5.3/10.5.4 limits, W/m^2 (text quotes W cm^-2; x1e4)
COOLING_LIMITS_W_M2: Dict[str, float] = {
    "water_1cm_copper_wall_100C": 700e4,
    "water_small_pipes_close_to_surface": 2000e4,
    "multiphase_subcooled_boiling": 2500e4,
    "vapour_phase_boiling": 150e4,
    "hypervapotron": 2000e4,
}


def wall_conduction_heat_flux(k_wall: float, delta_t: float, thickness: float) -> float:
    """*Derived* (Fourier law q = k dT / t) [W/m^2]; reproduces the sec. 10.5.3 example when the temperature drop
    across a 1 cm copper wall is ~180 K (k_Cu ~ 390 W/m/K)."""
    return k_wall * delta_t / thickness


def required_cooled_area(p_heat: float, heat_flux_limit: float) -> float:
    """*Derived*: minimum cooled surface area [m^2] = P_heat / q_max."""
    return p_heat / heat_flux_limit


# ----------------------------------------------------------------------------------------------------------------
# 18.2 Emission of electrons from metals
# ----------------------------------------------------------------------------------------------------------------


def image_potential(x: float) -> float:
    """eq-carter-18.1: V = e / (16 pi eps0 x) [V], x = distance from surface [m]."""
    return E_CHARGE / (16.0 * math.pi * EPS0 * x)


def fermi_dirac(energy_ev, fermi_ev: float, temperature: float):
    """eq-carter-18.2: p(E) = 1 / (1 + exp((E - E_F)/kT)); energies in eV, T in K."""
    kt = K_B * temperature / E_CHARGE
    return 1.0 / (1.0 + np.exp((np.asarray(energy_ev, dtype=float) - fermi_ev) / kt))


def escape_probability(phi_ev: float, temperature: float) -> float:
    """eq-carter-18.3 evaluated at E - E_F = phi (text after 18.3): exp(-phi/kT)."""
    return math.exp(-phi_ev * E_CHARGE / (K_B * temperature))


def richardson_constant() -> float:
    """eq-carter-18.5: A0 = 4 pi m0 e k^2 / h^3 [A m^-2 K^-2] (= 1.2017e6 = 120 A cm^-2 K^-2)."""
    return 4.0 * math.pi * M_E * E_CHARGE * K_B**2 / H_PLANCK**3


def richardson_dushman(temperature: float, phi_ev: float, a_r: float | None = None, alpha_ev_per_k: float = 0.0) -> float:
    """eq-carter-18.4 (alpha = 0) / eq-carter-18.6 (work-function temperature coefficient alpha in eV/K).

    J = A T^2 exp(-(phi + alpha T)/kT) [A m^-2]; ``a_r`` defaults to the theoretical A0 (18.5); practical surfaces need an
    experimental A_R (18.7). Valid for zero applied field, temperature-limited emission."""
    a = richardson_constant() if a_r is None else a_r
    return a * temperature**2 * math.exp(-(phi_ev + alpha_ev_per_k * temperature) * E_CHARGE / (K_B * temperature))


def schottky_barrier_lowering_ev(field: float) -> float:
    """eq-carter-18.9 for a planar diode, V_a/d = E [V/m]: delta_phi = sqrt(e E / (4 pi eps0)) [eV numerically = V]."""
    return math.sqrt(E_CHARGE * field / (4.0 * math.pi * EPS0))


def schottky_enhanced_current(temperature: float, phi_ev: float, field: float, a_r: float | None = None) -> float:
    """eq-carter-18.10 rearranged: J = A T^2 exp(-(phi - delta_phi)/kT) [A m^-2] with delta_phi from 18.9.
    Source form is the logarithmic relation ln(J/T^2) = ln A_R - phi/kT + (e/kT) sqrt(e V_a/(4 pi eps0 d))."""
    a = richardson_constant() if a_r is None else a_r
    dphi = schottky_barrier_lowering_ev(field)
    return a * temperature**2 * math.exp(-(phi_ev - dphi) * E_CHARGE / (K_B * temperature))


def fowler_nordheim_a(beta: float, phi_ev: float) -> float:
    """eq-carter-18.12: a = 1.5e-6 (beta^2/phi) exp(10.4/sqrt(phi)) (J in A cm^-2, V in V, phi in eV, beta in cm^-1)."""
    return 1.5e-6 * beta**2 / phi_ev * math.exp(10.4 / math.sqrt(phi_ev))


def fowler_nordheim_b(beta: float, phi_ev: float) -> float:
    """eq-carter-18.13: b = 6.44e7 phi^(3/2) / beta [V]."""
    return 6.44e7 * phi_ev**1.5 / beta


def fowler_nordheim_current_density(voltage: float, beta: float, phi_ev: float) -> float:
    """eq-carter-18.11: J = a V^2 exp(-b/V), returned in A m^-2 (the book's J is in A cm^-2).
    ``beta`` is the book's geometric factor with surface field E = beta * V; the unit of beta that makes a, b come out
    right (1/cm vs 1/m) is not stated -- the book's phrasing implies V in volts and beta in cm^-1."""
    a = fowler_nordheim_a(beta, phi_ev)
    b = fowler_nordheim_b(beta, phi_ev)
    return 1e4 * a * voltage**2 * math.exp(-b / voltage)


# ----------------------------------------------------------------------------------------------------------------
# 18.3 Secondary electron emission
# ----------------------------------------------------------------------------------------------------------------


def sey_xm(k: float) -> float:
    """eq-carter-18.18: non-trivial root of x_m = (1 - 1/k)(exp(x_m) - 1); requires k > 1."""
    if k <= 1.0:
        raise ValueError("k must exceed 1")
    c = 1.0 - 1.0 / k
    return _opt.brentq(lambda x: x - c * math.expm1(x), 1e-6, 100.0, xtol=1e-14)


def sey_universal(u, k: float):
    """eq-carter-18.17: delta/delta_m at normal incidence, u = E_p/E_pm; k is a fit parameter (1.25 .. 1.69 for 18 elements)."""
    u = np.asarray(u, dtype=float)
    xm = sey_xm(k)
    with np.errstate(divide="ignore", invalid="ignore"):
        val = (1.0 / (1.0 - math.exp(-xm))) * u ** (1.0 - k) * (1.0 - np.exp(-xm * u**k))
    return np.where(u > 0, val, 0.0)


def sey_furman_pivi(u, s: float):
    """eq-carter-18.19: delta/delta_m = s u / (s - 1 + u^s); s = 1.54 (Cu), 1.81 (stainless steel)."""
    u = np.asarray(u, dtype=float)
    return s * u / (s - 1.0 + u**s)


def delta_m_angle_furman_pivi(delta_m0: float, theta: float) -> float:
    """eq-carter-18.20: delta_m(theta) = delta_m(0) [1 + 0.66 (1 - cos^0.8 theta)]; theta in rad from the surface normal."""
    return delta_m0 * (1.0 + 0.66 * (1.0 - math.cos(theta) ** 0.8))


def e_pm_angle_furman_pivi(e_pm0: float, theta: float) -> float:
    """eq-carter-18.21: E_pm(theta) = E_pm(0) [1 + 0.7 (1 - cos theta)]."""
    return e_pm0 * (1.0 + 0.7 * (1.0 - math.cos(theta)))


def sey_oblique(e_p, delta_m0: float, e_pm0: float, s: float, theta: float):
    """eq-carter-18.22 with 18.20 and 18.21: absolute yield delta(E_p, theta)."""
    dm = delta_m_angle_furman_pivi(delta_m0, theta)
    epm = e_pm_angle_furman_pivi(e_pm0, theta)
    return dm * sey_furman_pivi(np.asarray(e_p, dtype=float) / epm, s)


def delta_m_angle_vaughan(delta_m0: float, theta: float, k_s_delta: float = 1.0) -> float:
    """eq-carter-18.23: delta_m(theta) = delta_m(0) [1 + k_s_delta theta^2 / (2 pi)] (theta in rad); k 0 (rough) .. 2 (smooth)."""
    return delta_m0 * (1.0 + k_s_delta * theta**2 / (2.0 * math.pi))


def e_pm_angle_vaughan(e_pm0: float, theta: float, k_sv: float = 1.0) -> float:
    """eq-carter-18.24: E_pm(theta) = E_pm(0) [1 + k_sV theta^2 / (2 pi)]."""
    return e_pm0 * (1.0 + k_sv * theta**2 / (2.0 * math.pi))


# ----------------------------------------------------------------------------------------------------------------
# 18.7.1 Voltage breakdown in vacuum (Kilpatrick)
# ----------------------------------------------------------------------------------------------------------------

KILPATRICK_K1 = 17e6  # V/m
KILPATRICK_K2 = 1.8e18  # V^3 m^-2 (W in V, E in V/m)


def kilpatrick_lhs(w_volts: float, e_field: float) -> float:
    """eq-carter-18.29 left-hand side W E^2 exp(-K1/E) [V^3/m^2]; breakdown threshold when it reaches K2 (valid for pulses
    >= 1 ms; W <= ~100 keV)."""
    return w_volts * e_field**2 * math.exp(-KILPATRICK_K1 / e_field)


def kilpatrick_dc_breakdown_voltage(gap: float) -> float:
    """eq-carter-18.29 with W = V and E = V/gap (plane electrodes, DC): voltage at which equality holds [V]."""
    f = lambda v: kilpatrick_lhs(v, v / gap) - KILPATRICK_K2
    return _opt.brentq(f, 1.0, 1e9)


def kilpatrick_v_star(gap: float, wavelength: float) -> float:
    """eq-carter-18.30: V* = (2 pi g / lambda)^2 (M0 c^2 / (pi e)) [V], M0 = hydrogen atom mass."""
    return (2.0 * math.pi * gap / wavelength) ** 2 * (M_H_ATOM * C0**2 / (math.pi * E_CHARGE))


def kilpatrick_rf_ion_energy(v1: float, gap: float, wavelength: float) -> float:
    """eq-carter-18.31: W ~ 0.63 V1^2 / V* [V] (transit-time-reduced ion energy for an RF gap voltage amplitude V1);
    only valid for V1 / V* <= 1."""
    vs = kilpatrick_v_star(gap, wavelength)
    if v1 > vs:
        raise ValueError("18.31 only valid for V1/V* <= 1")
    return 0.63 * v1**2 / vs


def kilpatrick_frequency_mhz(e_mv_per_m: float) -> float:
    """eq-carter-18.32: f[MHz] = 1.63 E^2 exp(-8.5/E), E in MV/m: frequency at which surface field E is the Kilpatrick limit."""
    return 1.63 * e_mv_per_m**2 * math.exp(-8.5 / e_mv_per_m)


def kilpatrick_max_field(frequency_hz: float) -> float:
    """Inverse of eq-carter-18.32 (*derived*): Kilpatrick surface-field limit [V/m] at ``frequency_hz``. The book notes the
    1/sqrt(f) trend stops being valid above ~1 GHz and the limit flattens at 20-40 GHz, so this is not a reliable 5.8 GHz limit."""
    f_mhz = frequency_hz / 1e6
    e = _opt.brentq(lambda x: kilpatrick_frequency_mhz(x) - f_mhz, 0.5, 1e4)
    return e * 1e6


# ----------------------------------------------------------------------------------------------------------------
# 19.2 / 19.3 magnetic circuits, permanent magnets
# ----------------------------------------------------------------------------------------------------------------


def boundary_angle_air(alpha2: float, mu_r: float) -> float:
    """eq-carter-19.16: tan(alpha1) = tan(alpha2) / mu_r, angles (rad) to the normal in air (1) and iron (2)."""
    return math.atan(math.tan(alpha2) / mu_r)


def required_mmf(h_iron: float, l_iron: float, b_gap: float, gap: float) -> float:
    """eq-carter-19.17 / 19.21: N I = L H_i + g B / mu0 [A-turns] (gap field H_a = B/mu0 with the same B in iron and gap)."""
    return l_iron * h_iron + gap * b_gap / MU0


def reluctance(l_iron: float, mu_r: float, area: float, gap: float) -> float:
    """eq-carter-19.19/19.20: R = (1/A)(L/mu + g/mu0), mu = mu_r mu0 [A-turn/Wb]; equal iron and gap area, linear iron."""
    return (l_iron / (mu_r * MU0) + gap / MU0) / area


def load_line_b(h_i: float, l_iron: float, gap: float, ni: float = 0.0) -> float:
    """eq-carter-19.22 (ni != 0) and eq-carter-19.24 (ni = 0): B_i = (mu0 L / g)(N I / L - H_i)."""
    return MU0 * l_iron / gap * (ni / l_iron - h_i)


def magnet_volume_min(v_gap: float, b_gap: float, bh_max: float) -> float:
    """eq-carter-19.27 (Evershed's criterion), *derived* form: V_i = V_a B_a^2 / (mu0 (BH)_max) [m^3], no leakage/fringing,
    H_a = B_a/mu0; bh_max = magnitude of the magnet energy product at the working point [J/m^3]."""
    return v_gap * b_gap**2 / (MU0 * bh_max)


def bh_max_linear(b_r: float, h_c: float) -> float:
    """*Derived*: for a straight demagnetisation line (Br, -Hc) the energy product peaks at B = Br/2, H = Hc/2 where
    BH = Br Hc / 4 [J/m^3] (Evershed optimum, cf. fig-carter-19.7)."""
    return b_r * h_c / 4.0


def dipole_fringe_ratio(d: float, h: float) -> float:
    """eq-carter-19.42: dPhi/Phi = (8d/pi) { ((h + c1 d)/(h - d)) ln((h + c1 d)/(d + c1 d)) - 1 }, c1 = 4/pi - 1.
    d = half-gap / R (inner magnet face) and h = outer magnet face / R, both normalised to the pole radius R.
    Note: eq. 19.39/19.40 print 'g' where 19.41 has 'd'; the 19.41 form (g -> d) is used."""
    c1 = 4.0 / math.pi - 1.0
    return 8.0 * d / math.pi * ((h + c1 * d) / (h - d) * math.log((h + c1 * d) / (d + c1 * d)) - 1.0)


def design_dipole_magnet(b_gap: float, radius: float, gap: float, b_r: float, h_c: float, tol: float = 1e-12,
                         max_iter: int = 200) -> Dict[str, float]:
    """Iterative sizing of a cylindrical permanent magnet pair (Carter 19.7.1, eqs 19.42-19.45) for a uniform ``b_gap``.

    ``radius`` = magnet (pole) radius R, ``gap`` = full gap between the two magnets (so d = gap / (2 R)); the magnet
    operates on a straight demagnetisation line through (0, Br) and (-Hc, 0). Leakage flux and iron reluctance are
    neglected (as in the book). Returns thickness [m], flux-density ratio B_m/B_g, magnet H_m [A/m] and iterations."""
    d = gap / (2.0 * radius)
    h = d * 2.0  # initial estimate
    for it in range(1, max_iter + 1):
        ratio = dipole_fringe_ratio(d, h)  # eq 19.42
        b_m = (1.0 + ratio) * b_gap  # eq 19.43
        if b_m >= b_r:
            raise ValueError("required magnet flux density exceeds remanence")
        h_m = (1.0 - b_m / b_r) * h_c  # eq 19.44
        h_new = (1.0 + b_gap / (MU0 * h_m)) * d  # eq 19.45
        if abs(h_new - h) < tol:
            h = h_new
            break
        h = h_new
    return {"thickness": (h - d) * radius, "b_m_over_b_g": b_m / b_gap, "h_m": h_m, "h_norm": h, "d_norm": d,
            "iterations": it}


# ----------------------------------------------------------------------------------------------------------------
# 20.2.2 DC load of the tube on its power supply
# ----------------------------------------------------------------------------------------------------------------


def linear_beam_dc_resistance(perveance: float, v_a: float) -> float:
    """eq-carter-20.1: R_L = 1 / (K sqrt(V_a)) [ohm], K in A V^-1.5 (space-charge-limited linear-beam tube; I = K V^1.5)."""
    return 1.0 / (perveance * math.sqrt(v_a))


def crossed_field_current(v_a: float, v_threshold: float, r_incremental: float) -> float:
    """eq-carter-20.2: I0 = (V_a - V_T)/R_L [A] for V_a > V_T (zero below threshold; ideal diode + resistor + V_T source)."""
    return max(0.0, (v_a - v_threshold) / r_incremental)


def crossed_field_voltage(i0: float, v_threshold: float, r_incremental: float) -> float:
    """*Derived* inverse of eq-carter-20.2: V_a = V_T + R_L I0 [V]."""
    return v_threshold + r_incremental * i0
