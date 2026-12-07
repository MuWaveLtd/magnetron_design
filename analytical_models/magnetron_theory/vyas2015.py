"""Vyas, Maurya, Verma, Singh, IEEE Trans. Plasma Sci. 43(10), 3615-3619 (2015),
"Synthesis and Simulation Studies of a 10-kW 2.45-GHz CW Magnetron".

Empirical strap-and-vane synthesis equations (1)-(9), originally from Collins, *Microwave Magnetrons* (1948),
and Brown, NASA CR-3383 (1981).  The paper's formulas use CGS-style units: B in gauss, lengths in cm, V in volts.
The functions below take SI inputs (m, T, V, A, Hz) and return SI, except ``*_gauss`` helpers.

The dimensionless constants ``v``, ``b``, ``A``, ``i`` are read by the authors from curves fitted to Table I
(Fig. 2) and are therefore *inputs* here; the paper gives no closed form for them.

Validity: this is an initial-sizing heuristic for ~1-30 kW, 2.45 GHz CW vane magnetrons.  The authors' own
frequency-domain simulation moved the pi-mode by 5 % after synthesis (2.346 -> 2.476 GHz).
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Dict

from scipy.constants import c as C0

_CM = 1e-2  # m per cm


def wavelength_cm(frequency: float) -> float:
    """Free-space wavelength [cm] at ``frequency`` [Hz]."""
    return C0 / frequency / _CM


def sigma_ratio(n_resonators: int, form: str = "n4") -> float:
    """eq-vyas2015-5: sigma = rc/ra ~ (N-4)/(N+4) ~ 0.85 - 3.83/N.

    ``form='n4'`` gives (N-4)/(N+4); ``form='linear'`` gives 0.85 - 3.83/N (the two differ by ~9 % at N = 10).
    """
    if form == "n4":
        return (n_resonators - 4) / (n_resonators + 4)
    if form == "linear":
        return 0.85 - 3.83 / n_resonators
    raise ValueError("form must be 'n4' or 'linear'")


def anode_radius(frequency: float, n_resonators: int, v_anode: float, v_const: float) -> float:
    """eq-vyas2015-2: ra = (lambda N / 6320) sqrt(V/v)   [m]."""
    return wavelength_cm(frequency) * n_resonators / 6320.0 * math.sqrt(v_anode / v_const) * _CM


def cathode_radius(frequency: float, n_resonators: int, v_anode: float, v_const: float, sigma: float) -> float:
    """eq-vyas2015-3: rc = lambda N sigma sqrt(V/v) / 6320 = sigma * ra   [m]."""
    return sigma * anode_radius(frequency, n_resonators, v_anode, v_const)


def anode_height(frequency: float, n_resonators: int, i_anode: float, v_anode: float,
                 a_const: float, i_const: float, v_const: float) -> float:
    """eq-vyas2015-4: h = 2.39 lambda (N/A)(I/i)(v/V)   [m]."""
    lam = wavelength_cm(frequency)
    return 2.39 * lam * (n_resonators / a_const) * (i_anode / i_const) * (v_const / v_anode) * _CM


def magnetic_field_gauss(frequency: float, n_resonators: int, sigma: float, b_const: float) -> float:
    """eq-vyas2015-1: B = b * 42400 / (lambda N (1 - sigma^2))   [gauss]."""
    return b_const * 42400.0 / (wavelength_cm(frequency) * n_resonators * (1.0 - sigma ** 2))


def characteristic_field_gauss(frequency: float, n_resonators: int, sigma: float) -> float:
    """eq-vyas2015-8: B0 = 21200 / (n lambda (1 - rc^2/ra^2)), n = N/2   [gauss].

    Equal to Carter eq. (15.23) in CGS-style units; note B = b * B0 follows from eq. (1) and (8).
    """
    return 21200.0 / ((n_resonators / 2) * wavelength_cm(frequency) * (1.0 - sigma ** 2))


def electronic_efficiency(b_over_b0: float) -> float:
    """eq-vyas2015-7: eta_e = (2 B/B0 - 2)/(2 B/B0 - 1).

    NOT the same as Carter eq. (15.49), (2 B/B0 - 3)/(2 B/B0 - 1): Vyas/Collins correspond to
    eta_e = 1 - V0/V_T, Carter to 1 - 2 V0/V_T.  See the discrepancy note in the equations file.
    """
    return (2.0 * b_over_b0 - 2.0) / (2.0 * b_over_b0 - 1.0)


def b_over_b0_from_efficiency(eta_e: float) -> float:
    """Inverse of eq-vyas2015-7 (derived): B/B0 = (2 - eta_e)/(2 (1 - eta_e))."""
    if not 0.0 <= eta_e < 1.0:
        raise ValueError("eta_e must satisfy 0 <= eta_e < 1")
    return (2.0 - eta_e) / (2.0 * (1.0 - eta_e))


@dataclass
class VaneGeometry:
    """Eq. (9) normalised vane/strap dimensions [m] (valid as printed for the 2.45 GHz 1 kW tube they were fitted to)."""
    end_gap_min: float
    strap_width: float
    strap_thickness: float
    strap_inner_radius: float
    strap_outer_radius: float
    vane_length: float
    vane_thickness: float


def vane_and_strap_geometry(frequency: float, n_resonators: int, r_anode: float) -> VaneGeometry:
    """eq-vyas2015-9: leg(min)=0.057 lam, Ws=0.0118 lam, hs=0.0066 lam, rmis=ra+0.025 lam, rmos=ra+0.044 lam,
    lv=0.11 lam, tv=0.64*2 pi ra/N.  (Paper labels hs 'mean inner strap radius' in the text; Fig. 1 shows it as strap
    thickness - see the equations note.)"""
    lam = wavelength_cm(frequency) * _CM
    return VaneGeometry(
        end_gap_min=0.057 * lam, strap_width=0.0118 * lam, strap_thickness=0.0066 * lam,
        strap_inner_radius=r_anode + 0.025 * lam, strap_outer_radius=r_anode + 0.044 * lam,
        vane_length=0.11 * lam, vane_thickness=0.64 * 2 * math.pi * r_anode / n_resonators)


def dc_operating_point(p_out: float, eta_total: float, z_dc: float) -> Dict[str, float]:
    """Pdc = P/eta, V = sqrt(Pdc Zdc), I = V/Zdc.  (Paper text gives 12.7 kV / 1.1 A, which corresponds to
    eta = 71.6 % rather than the stated 75 %; see discrepancy 3.)"""
    p_dc = p_out / eta_total
    v = math.sqrt(p_dc * z_dc)
    return {"p_dc": p_dc, "v": v, "i": v / z_dc}


def circuit_efficiency_from_q(q_loaded: float, q_external: float) -> float:
    """eq-vyas2015-10: eta_c = Ql/Qext."""
    return q_loaded / q_external


def loaded_q(f0: float, bandwidth: float) -> float:
    """eq-vyas2015-10: Ql = f0 / delta_f."""
    return f0 / bandwidth
