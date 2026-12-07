# Dimensionless parameters, specification inputs and scaling laws (Carter §15.7.1–15.7.2)
Sources: sec-carter-15.7.1, sec-carter-15.7.2, eqs. (15.143)–(15.145), Table 15.4 — printed pp. 619–621 (PDF 654–656)      Priority: Core (scaling) / Prerequisite (Table 15.4)      Status: verified

## Role in the 5.8 GHz / 10–100 kW CW design model
Magnetrons are designed by scaling existing tubes. This section states what must be kept equal for two magnetrons to be equivalent
(geometric + dynamic similarity) and therefore how a known design can be moved to 5.8 GHz, and Table 15.4 supplies the initial
efficiency/impedance assumptions used to start the procedure (`carter_ch15e_design_procedure.md`).

## Starting assumptions
* Geometric similarity: all dimensions *and* the π-mode wavelength scale by the same factor (so r_a ω_s, N_v, r_c/r_a, L_a/λ … are kept).
* Dynamic similarity: same normalised parameters. Anode voltage and magnetic field are normalised to the characteristic voltage V_0
  (eq-carter-15.22) and characteristic field B_0 (eq-carter-15.23); the point (B_0, V_0) lies on the cut-off curve of the diode.
* Current scale I_0 = the diode current just at cut-off ≈ 0.7 × Child–Langmuir current (a function of r_a/r_c only, if emission is space-charge limited, §8.5);
  P_0 = I_0 V_0, G_0 = I_0/V_0. Any two of (B, V_a, I_a) fix an operating point, so a **universal performance chart** exists in terms of G/G_0 vs the
  normalised E (field) and U (voltage) — valid for all geometrically similar tubes with identical normalised values.
* Alternative set [Clogston, ref. 64] assuming geometric similarity: v, b, i below (η = e/m_0 — Inference from dimensional analysis; η is not
  defined on these pages).

## Derivation outline
1. Normalise V_a, B_z, I_a with natural scales that contain only r_a, ω_s and constants.
2. v = ηV_a/(r_a²ω_s²) equals V_a/(2V_0) by eq-carter-15.22 (derived consistency).
3. b = ηB_z/ω_s is the ratio of electron cyclotron frequency to the synchronous-wave angular velocity.
4. i = ηI_a/(ε_0 r_a³ω_s³) is dimensionless (check: A·(C/kg)/(F/m · m³ · s⁻³) = 1) — a current normalised by the space-charge scale ε_0 r³ω³/η.

## Results
$$v=\frac{\eta V_a}{r_a^2\omega_s^2}\ (15.143),\qquad b=\frac{\eta B_z}{\omega_s}=\frac{\omega_c}{\omega_s}\ (15.144),\qquad i=\frac{\eta I_a}{\varepsilon_0 r_a^3\omega_s^3}\ (15.145)$$
Specification inputs (§15.7.2, Table 15.4 = tbl-carter-15.4): the specification is frequency, output power, duty cycle; use efficiency + DC impedance, not perveance
(the current does not obey the 3/2 power law). Circuit efficiency typically 90–95 % up to 3 GHz, 70–80 % at 9 GHz, 50–60 % at 24 GHz.
CW rows: strapped 0.9 GHz 30–100 kW, 3–6 A, 3.0–5.0 kΩ, 80–90 %; strapped 2.45 GHz 0.2–30 kW, 2–40 A, 3.0–7.0 kΩ, 65–70 %.

## Implied scaling laws (**Inference**, derived from the similarity statement; coded in `geometric_scaling_factors`, `power_scaling_limits`)
Keeping N_v and (v, b, i) fixed while changing π-mode frequency f → s·f:
| Quantity | Factor | Why |
|---|---|---|
| lengths (r_a, r_c, L_a, t, L_th, pitch) | 1/s | geometric similarity |
| V_0, V_a, V_T | 1 | v fixed and r_aω_s fixed (eq-carter-15.22) |
| B_0, B_z | s | b = ηB_z/ω_s fixed; ω_s ∝ f |
| I_a | 1 | i fixed, r_a³ω_s³ fixed |
| P_dc, P_rf, Z_dc | 1 | V, I fixed |
| J_c (current/area) | s² | I fixed, area ∝ 1/s² |
| P_a per vane-tip area | s² | ditto |
| (T_v − T_r) = P_a L_th/(κA_v) | s | L_th ∝ 1/s, A_v ∝ 1/s² |
| ω_c/ω, V_T(π−1)/V_a | 1 | dimensionless |
Consequence: a fixed-power tube cannot be shrunk to a higher frequency without raising J_c ∝ f² and ΔT ∝ f; conversely at fixed limits the
allowable power falls as f⁻² (J_c) or f⁻¹ (thermal), unless N_v is increased (thermal ∝ N_v) or the geometry is changed. With ω_s ∝ 1/N_v,
r_a ∝ N_v/f at fixed V_0, and B_z ∝ f/N_v at fixed r_c/r_a — more vanes lower the field and enlarge the anode.
The efficiency data in Table 15.4 and the 90–95 → 50–60 % circuit efficiency fall are the book's evidence that similarity does **not** hold
exactly (losses scale unfavourably with f); and the text states CW magnetrons are hard to scale above 2.45 GHz.

## Applicability and limits
* Similarity holds only for non-relativistic, space-charge limited emission, and identical mode (π) and N_v; surface resistivity/skin depth do not scale
  geometrically (so Q_U, circuit efficiency worsen with f); secondary emission and cathode materials do not scale either.
* Table 15.4 gives typical, not limiting, values from manufacturers' data sheets; pulsed rows are peak values; 5.8 GHz CW is not tabulated.

## Numbers worth remembering
Case study dimensionless values (computed by us from Table 15.6 numbers, Inference): v ≈ 5.9–6.0, b = ω_c/ω_s ≈ 26 (ω_c/ω = 3.7, ω_s = 2ω/14), i ≈ 6.5.
The ratio v = V_a/(2V_0) ≈ 6 means V_a = 12 V_0 at the threshold point.

## Linked assets
eq-carter-15.143, 15.144, 15.145; eq-carter-15.22, 15.23, 15.25 (other units); tbl-carter-15.4; ex-carter-15.7.3; code `norm_voltage`, `norm_field`, `norm_current`.

## Open questions, ambiguities, suspected errata in the source
* η is not defined on these pages (taken as e/m_0). ω_s in (15.143)–(15.145) is the synchronous angular velocity of the operating mode (π-mode: ω_s = 2ω/N_v).
* The universal-performance-chart statement uses G/G_0 vs "E" and "U" normalised quantities, defined in §15.4/Fig. 15.27 (other unit); no equation is numbered for I_0, P_0, G_0 here.
* Table 15.4 powers/currents for pulsed rows are peak; duty not tabulated beyond "pulse".
