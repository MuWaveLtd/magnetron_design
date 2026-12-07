"""Carter, *Microwave and RF Vacuum Electronic Power Sources* (2018), Sec. 15.7 "Magnetron Design".

Unit ``carter_ch15e``: dimensionless parameters (15.143)-(15.145), the Slater-ratio / modified-Slater-factor
hub criterion (15.147)-(15.154), the vane-tip thermal estimate (15.155)-(15.156) and the ordered design procedure of
the 500 kW, 915 MHz CW case study (Sec. 15.7.3, Tables 15.4-15.6).

All functions are pure, SI in / SI out (volts, tesla, metres, amperes, kelvin, rad/s). ``omega`` is the angular
frequency of the pi-mode, ``omega_s = 2*omega/N_v`` is the angular velocity of the synchronous wave (pi-mode,
n = N_v/2).  The cylindrical-diode relations (15.22), (15.23), (15.25), (15.40), (15.49) live in other extraction
units (eq-carter-15.22 etc.); they are re-implemented here only as thin helpers so that the design procedure is
self-contained.  Everything assumes the non-relativistic, rigid-spoke / Hartree picture of Carter Ch. 15.

Free (design-choice) quantities of the procedure: overall efficiency, DC impedance, circuit efficiency, Va/VT,
Slater factor R', anode length La/lambda, vane thickness t, thermal path L_th, cooling temperature Tr, cathode
return fraction and the number of vanes N_v.  Everything else is derived.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Sequence

from scipy.constants import c as C0, e as E_CHARGE, epsilon_0 as EPS0, m_e as M_E, pi

ETA_E_M = E_CHARGE / M_E  # electron charge-to-mass ratio e/m0 [C/kg]
KAPPA_COPPER = 401.0  # W m^-1 K^-1, value used in Carter Sec. 15.7.3
T_MAX_DESIGN = 773.0  # K (500 C): Carter's design limit for the vane tips
T_MAX_RECRYSTALLISATION = 973.0  # K (700 C): OFHC copper recrystallisation limit quoted by Carter


# ----------------------------------------------------------------------------------------------------------------
# Characteristic point and threshold line (helpers; owned by other units: eq-carter-15.22/23/25/40/49)
# ----------------------------------------------------------------------------------------------------------------
def omega_s_pi_mode(omega: float, n_vanes: int) -> float:
    """Synchronous angular velocity of the pi-mode, omega_s = omega / n with n = N_v/2 (rad/s)."""
    return 2.0 * omega / n_vanes


def characteristic_voltage(r_a: float, omega_s: float) -> float:
    """eq-carter-15.22: V0 = (m0 / 2e) r_a^2 omega_s^2  [V]."""
    return 0.5 / ETA_E_M * (r_a * omega_s) ** 2


def characteristic_field(r_a: float, r_c: float, omega_s: float) -> float:
    """eq-carter-15.23: B0 = (2 m0 omega_s / e) / (1 - r_c^2/r_a^2)  [T]."""
    return 2.0 * omega_s / ETA_E_M / (1.0 - (r_c / r_a) ** 2)


def threshold_voltage_ratio(b_ratio: float) -> float:
    """eq-carter-15.40: V_T/V0 = 2 Bz/B0 - 1."""
    return 2.0 * b_ratio - 1.0


def b_ratio_from_threshold(vt_over_v0: float) -> float:
    """Inverse of eq-carter-15.40 (derived): Bz/B0 = (V_T/V0 + 1)/2."""
    return 0.5 * (vt_over_v0 + 1.0)


def electronic_efficiency(b_ratio: float) -> float:
    """eq-carter-15.49: eta_e ~ (2 Bz - 3 B0)/(2 Bz - B0), valid for Va ~ V_T, anode-only losses."""
    return (2.0 * b_ratio - 3.0) / (2.0 * b_ratio - 1.0)


def b_ratio_from_electronic_efficiency(eta_e: float) -> float:
    """Inverse of eq-carter-15.49 (derived): Bz/B0 = (3 - eta_e) / (2 (1 - eta_e)); requires eta_e < 1."""
    if not 0.0 <= eta_e < 1.0:
        raise ValueError("eta_e must satisfy 0 <= eta_e < 1")
    return (3.0 - eta_e) / (2.0 * (1.0 - eta_e))


def cutoff_voltage_from_ratio(v0: float, b_ratio: float) -> float:
    """eq-carter-15.25 evaluated at the anode: Hull cut-off voltage V_H = V0 (Bz/B0)^2  [V]."""
    return v0 * b_ratio ** 2


def threshold_voltage_mode(r_a: float, r_c: float, omega: float, n_mode: int, b_z: float) -> float:
    """Threshold voltage of azimuthal mode n (eq-carter-15.40 with V0, B0 from 15.22/15.23, omega_s = omega/n).

    Carter Sec. 15.7.3 step vi uses the *same* omega for the pi-1 mode (n = N_v/2 - 1) as for the pi mode,
    which is an approximation (the real pi-1 frequency differs).
    """
    w_s = omega / n_mode
    v0 = characteristic_voltage(r_a, w_s)
    b0 = characteristic_field(r_a, r_c, w_s)
    return v0 * threshold_voltage_ratio(b_z / b0)


def field_for_threshold(v_a: float, r_a: float, r_c: float, omega_s: float) -> float:
    """Bz such that V_T = Va (operating at threshold): Bz = B0 (Va/V0 + 1)/2  (eq-carter-15.40 inverted)."""
    v0 = characteristic_voltage(r_a, omega_s)
    return characteristic_field(r_a, r_c, omega_s) * b_ratio_from_threshold(v_a / v0)


def cyclotron_to_operating_frequency(b_z: float, omega: float) -> float:
    """omega_c / omega with omega_c = e Bz / m0 (Carter step v checks this is far from 1; quotes 3.7)."""
    return ETA_E_M * b_z / omega


# ----------------------------------------------------------------------------------------------------------------
# Sec. 15.7.1  Dimensionless parameters
# ----------------------------------------------------------------------------------------------------------------
def norm_voltage(v_a: float, r_a: float, omega_s: float) -> float:
    """eq-carter-15.143: v = eta V_a / (r_a^2 omega_s^2), eta = e/m0.  Equals Va/(2 V0)."""
    return ETA_E_M * v_a / (r_a * omega_s) ** 2


def norm_field(b_z: float, omega_s: float) -> float:
    """eq-carter-15.144: b = eta Bz / omega_s = omega_c / omega_s."""
    return ETA_E_M * b_z / omega_s


def norm_current(i_a: float, r_a: float, omega_s: float) -> float:
    """eq-carter-15.145: i = eta I_a / (eps0 r_a^3 omega_s^3)."""
    return ETA_E_M * i_a / (EPS0 * r_a ** 3 * omega_s ** 3)


# ----------------------------------------------------------------------------------------------------------------
# Sec. 15.7.3  Case-study steps
# ----------------------------------------------------------------------------------------------------------------
def dc_operating_point(p_out: float, eta_overall: float, z_dc: float) -> Dict[str, float]:
    """Step (i): Pdc = Pout/eta, V = sqrt(Pdc Zdc), I = V/Zdc (no numbered equation; Ohm's law and definitions)."""
    p_dc = p_out / eta_overall
    v_a = math.sqrt(p_dc * z_dc)
    return {"p_dc": p_dc, "v_a": v_a, "i_a": v_a / z_dc}


def anode_radius(v0: float, omega: float, n_vanes: int) -> float:
    """eq-carter-15.146: r_a = sqrt(2 (e/m0) V0) / (2 omega) * N_v   [m]  (omega = 2 pi f of the pi-mode)."""
    return math.sqrt(2.0 * ETA_E_M * v0) / (2.0 * omega) * n_vanes


def planar_field_ratio(d_over_p: float, h_over_p: float, exact: bool = True) -> float:
    """eq-carter-15.147: Ex(x,d)/Ex(x,h) = sinh(pi d/p)/sinh(pi h/p) ~ exp(pi (d-h)/p)  (approximation for d/p > 2)."""
    if exact:
        return math.sinh(pi * d_over_p) / math.sinh(pi * h_over_p)
    return math.exp(pi * (d_over_p - h_over_p))


def slater_ratio_planar_definition(d: float, h: float, p: float) -> float:
    """eq-carter-15.148 (right-hand form): R = pi (h - d)/p."""
    return pi * (h - d) / p


def planar_cutoff_relation(d_over_h: float) -> float:
    """eq-carter-15.149: Va/V_H = (d/h)(2 - d/h) (planar hub of relative depth d/h at Hull cut-off scaling)."""
    return d_over_h * (2.0 - d_over_h)


def planar_hub_depth(va_over_vh: float) -> float:
    """eq-carter-15.150: d/h = 1 - sqrt(1 - Va/V_H)."""
    return 1.0 - math.sqrt(1.0 - va_over_vh)


def slater_ratio_planar(h_over_p: float, va_over_vh: float) -> float:
    """eq-carter-15.151: R = (pi h / p) sqrt(1 - Va/V_H)."""
    return pi * h_over_p * math.sqrt(1.0 - va_over_vh)


def planar_equivalents(r_a: float, r_c: float, n_vanes: int) -> Dict[str, float]:
    """eq-carter-15.152, eq-carter-15.153: h = r_a - r_c and p = pi (r_a + r_c)/N_v (mean-circumference pitch)."""
    return {"h": r_a - r_c, "p": pi * (r_a + r_c) / n_vanes}


def modified_slater_factor(n_vanes: int, r_a: float, r_c: float, va_over_vh: float) -> float:
    """eq-carter-15.154 with the sign that follows from (15.151)-(15.153):

        R' = N_v (r_a - r_c)/(r_a + r_c) * sqrt(1 - Va/V_H)   (> 0)

    The printed equation has (r_c - r_a)/(r_c + r_a), which is negative for r_c < r_a (suspected misprint,
    see knowledge/equations/carter_ch15e.md).  The positive form reproduces the case study (R' ~ 2).
    """
    return n_vanes * (r_a - r_c) / (r_a + r_c) * math.sqrt(1.0 - va_over_vh)


def cathode_radius_for_slater(n_vanes: int, r_a: float, va_over_vh: float, r_prime: float = 2.0) -> float:
    """Design inversion of eq-carter-15.154 (derived): r_c = r_a (1 - k)/(1 + k), k = R'/(N_v sqrt(1 - Va/V_H))."""
    k = r_prime / (n_vanes * math.sqrt(1.0 - va_over_vh))
    if not 0.0 < k < 1.0:
        raise ValueError("no cathode radius satisfies R' for this N_v (k = %.3f must lie in (0,1))" % k)
    return r_a * (1.0 - k) / (1.0 + k)


def anode_dissipation(p_dc: float, p_rf: float) -> float:
    """eq-carter-15.155: Pa = Pdc - Prf (cathode back-bombardment power neglected)."""
    return p_dc - p_rf


def vane_area(n_vanes: int, thickness: float, length: float) -> float:
    """Total vane cross-section normal to the (radial) heat flow, A_v = N_v t L_a.

    Inference: Carter does not state this expression; it reproduces the Tv column of Table 15.5 to 0.3 %.
    """
    return n_vanes * thickness * length


def vane_tip_temperature(p_a: float, l_th: float, a_v: float, t_r: float = 293.0,
                         kappa: float = KAPPA_COPPER) -> float:
    """eq-carter-15.156: Tv = Pa L_th /(kappa A_v) + Tr   [K]."""
    return p_a * l_th / (kappa * a_v) + t_r


def cathode_current_density(i_anode: float, r_c: float, length: float, return_fraction: float = 0.75) -> float:
    """Cathode emission current density [A/m^2]: Ic = Ia/(1 - f_return), Jc = Ic/(2 pi r_c L_a).

    Carter: if 75 % of the electrons return to the cathode, Ic = 4 Ia (Sec. 15.7.3 step iv).
    """
    return i_anode / (1.0 - return_fraction) / (2.0 * pi * r_c * length)


# ----------------------------------------------------------------------------------------------------------------
# End-to-end design procedure
# ----------------------------------------------------------------------------------------------------------------
@dataclass
class MagnetronDesign:
    frequency: float
    n_vanes: int
    p_out: float
    eta_overall: float
    z_dc: float
    p_dc: float
    v_a: float
    i_a: float
    eta_e: float
    b_over_b0_design: float
    vt_over_v0: float
    v0: float
    v_cutoff: float
    r_a: float
    r_c: float
    l_a: float
    b0: float
    b_z: float
    omega_c_over_omega: float
    slater_factor: float
    j_cathode: float
    p_anode: float
    t_vane_tip: float
    v_threshold_pi_minus_1: float
    pitch: float
    vane_thickness: float
    extras: Dict[str, float] = field(default_factory=dict)

    def as_dict(self) -> Dict[str, float]:
        return asdict(self)


def design_from_specs(
    frequency: float,
    p_out: float,
    eta_overall: float,
    z_dc: float,
    n_vanes: int,
    eta_circuit: float = 0.90,
    va_over_vt: float = 1.0,
    slater_r_prime: float = 2.0,
    l_a_over_lambda: float = 0.16,
    vane_thickness: float = 0.012,
    l_th: float = 0.010,
    t_r: float = 293.0,
    return_fraction: float = 0.75,
    kappa: float = KAPPA_COPPER,
    v0_override: float | None = None,
    thickness_over_pitch: float | None = None,
) -> MagnetronDesign:
    """Carter Sec. 15.7.3 design procedure, i)-vi), as one function.

    Inputs: pi-mode ``frequency`` [Hz], RF output ``p_out`` [W], ``eta_overall`` and DC impedance ``z_dc`` [ohm]
    (step i), ``n_vanes`` and the design choices listed in the module docstring.
    ``v0_override`` replaces V0 (step iii) by a given value, e.g. the book's rounded 3.7 kV.
    ``thickness_over_pitch`` (e.g. 0.5), if given, overrides ``vane_thickness`` by t = ratio * pitch (pitch =
    2 pi r_a/N_v).  Carter chooses t = 12 mm for a pitch of 20 mm.

    Steps: (i) Pdc, Va, Ia from Pout, eta, Zdc; (ii) eta_e = eta/eta_circuit -> Bz/B0 via (15.49) inverse,
    V_T/V0 via (15.40); (iii) V_T = Va/(Va/V_T) -> V0 = V_T/(V_T/V0), V_H via (15.25); (iv) r_a via (15.146), r_c
    from R' via (15.154), La = 0.16 lambda, Jc, Pa (15.155), Tv (15.156); (v) B0 (15.23), Bz = (Bz/B0) B0;
    (vi) pi-1 threshold from (15.40) with n = N_v/2 - 1.
    """
    omega = 2.0 * pi * frequency
    lam = C0 / frequency
    dc = dc_operating_point(p_out, eta_overall, z_dc)
    eta_e = eta_overall / eta_circuit
    b_ratio = b_ratio_from_electronic_efficiency(eta_e)
    vt_over_v0 = threshold_voltage_ratio(b_ratio)
    v_t = dc["v_a"] / va_over_vt
    v0 = v0_override if v0_override is not None else v_t / vt_over_v0
    v_h = cutoff_voltage_from_ratio(v0, b_ratio)
    r_a = anode_radius(v0, omega, n_vanes)
    r_c = cathode_radius_for_slater(n_vanes, r_a, dc["v_a"] / v_h, slater_r_prime)
    l_a = l_a_over_lambda * lam
    pitch = 2.0 * pi * r_a / n_vanes
    t = thickness_over_pitch * pitch if thickness_over_pitch is not None else vane_thickness
    p_a = anode_dissipation(dc["p_dc"], p_out)
    t_v = vane_tip_temperature(p_a, l_th, vane_area(n_vanes, t, l_a), t_r, kappa)
    w_s = omega_s_pi_mode(omega, n_vanes)
    b0 = characteristic_field(r_a, r_c, w_s)
    b_z = b_ratio * b0
    v_pi1 = threshold_voltage_mode(r_a, r_c, omega, n_vanes // 2 - 1, b_z)
    return MagnetronDesign(
        frequency=frequency, n_vanes=n_vanes, p_out=p_out, eta_overall=eta_overall, z_dc=z_dc,
        p_dc=dc["p_dc"], v_a=dc["v_a"], i_a=dc["i_a"], eta_e=eta_e, b_over_b0_design=b_ratio,
        vt_over_v0=vt_over_v0, v0=v0, v_cutoff=v_h, r_a=r_a, r_c=r_c, l_a=l_a, b0=b0, b_z=b_z,
        omega_c_over_omega=cyclotron_to_operating_frequency(b_z, omega),
        slater_factor=modified_slater_factor(n_vanes, r_a, r_c, dc["v_a"] / v_h),
        j_cathode=cathode_current_density(dc["i_a"], r_c, l_a, return_fraction),
        p_anode=p_a, t_vane_tip=t_v, v_threshold_pi_minus_1=v_pi1, pitch=pitch, vane_thickness=t,
    )


def vane_number_table(frequency: float, p_out: float, eta_overall: float, z_dc: float,
                      n_vanes: Sequence[int] = range(8, 26, 2), **kw) -> List[MagnetronDesign]:
    """Table 15.5 equivalent: one design per N_v (r_a, r_c, Jc, Tv, ...)."""
    return [design_from_specs(frequency, p_out, eta_overall, z_dc, n, **kw) for n in n_vanes]


def minimum_vane_number(designs: Sequence[MagnetronDesign], t_limit: float = T_MAX_DESIGN) -> MagnetronDesign:
    """Smallest N_v whose vane-tip temperature is <= t_limit (Carter picks the smallest N_v to keep the pi-1 mode
    well separated, subject to the 773 K vane-tip limit)."""
    ok = [d for d in designs if d.t_vane_tip <= t_limit]
    if not ok:
        raise ValueError("no vane number meets the vane-tip temperature limit")
    return min(ok, key=lambda d: d.n_vanes)


# ----------------------------------------------------------------------------------------------------------------
# Similarity (frequency) scaling implied by Sec. 15.7.1  --  Inference, not stated as equations by Carter
# ----------------------------------------------------------------------------------------------------------------
def geometric_scaling_factors(f_old: float, f_new: float) -> Dict[str, float]:
    """Factors (new/old) for exact geometric + dynamic similarity at fixed N_v and fixed v, b, i (15.143-15.145).

    Lengths ~ 1/f; V0, Va (hence V), I, P_dc and Z_dc unchanged; B ~ f; cathode current density Jc ~ f^2;
    anode power per vane-tip area ~ f^2 and the vane-tip temperature rise ~ f (L_th ~ 1/f, A_v ~ 1/f^2).
    """
    s = f_new / f_old
    return {"length": 1.0 / s, "voltage": 1.0, "current": 1.0, "power": 1.0, "impedance": 1.0,
            "magnetic_field": s, "cathode_current_density": s ** 2, "vane_tip_temperature_rise": s}


def power_scaling_limits(p_ref: float, f_ref: float, f_new: float) -> Dict[str, float]:
    """Inference: maximum power at f_new if the reference design sits exactly at its limit, with N_v and the
    similarity variables fixed: Jc-limited P ~ f^-2 (V fixed, I ~ cathode area), thermal-limited P ~ f^-1."""
    s = f_new / f_ref
    return {"p_cathode_limited": p_ref / s ** 2, "p_thermal_limited": p_ref / s}
