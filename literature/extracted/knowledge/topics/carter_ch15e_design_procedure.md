# Carter's magnetron design procedure and the 500 kW / 915 MHz CW case study
Sources: sec-carter-15.7, sec-carter-15.7.2, sec-carter-15.7.3, ex-carter-15.7.3 — printed pp. 620–625 (PDF 655–660)      Priority: Core      Status: verified (equations/tables checked against crops; code reproduces the case study, see worked example JSON)

## Role in the 5.8 GHz / 10–100 kW CW design model
This is the book's own recipe that turns (frequency, power, DC impedance, efficiency) into a first-cut anode radius, cathode radius,
anode length, magnetic field and operating voltage, and then checks three limits: vane-tip temperature, cathode current density
and π−1 mode threshold. It is the only complete, numerically documented, CW high-power design in the book, so it is the benchmark
for `analytical_models/magnetron_theory/carter_ch15e.py::design_from_specs`. The same chain, with 5.8 GHz inputs, gives the baseline
geometry of the project (see "Application to 5.8 GHz" below, which is **Inference**, not in the book).

## Starting assumptions
* Source facts: conceptual design only, based on the Hartree/threshold theory of §15.2 (π-mode synchronous wave, characteristic
  voltage and field V0, B0) and on the rigid-spoke picture; non-relativistic; a vane-type (strapped or coaxial) cylindrical anode
  with N_v resonators; operation near the threshold line (V_a ≈ V_T, Figure 15.27).
* The result is a *starting point*; the text states that real tubes behave unexpectedly (§15.7.4) and that the design formulae
  rest on simplifying assumptions. Carter also says his steps are not identical to Shibata's but give "very nearly the same results".
* Specification set (§15.7.2): frequency, output power, duty cycle. Because the current does not follow the 3/2 power law,
  *perveance is not used*; instead an efficiency and a DC impedance are assumed (Table 15.4) to get V_a and I_a.

## Derivation outline — ordered executable algorithm
Inputs: f (π-mode frequency), P_out, η_overall, Z_dc, η_circuit, N_v (chosen, see step 9), design choices R′, L_a/λ, t, L_th, T_r, κ.
ω = 2πf, ω_s = 2ω/N_v (π-mode, n = N_v/2), λ = c/f.

1. **DC operating point** (step i, no numbered equation): P_dc = P_out/η_overall; V_a = √(P_dc·Z_dc); I_a = V_a/Z_dc.
   Choose η_overall and Z_dc from Table 15.4 (tbl-carter-15.4); choose Z_dc "as low as possible" to keep V_a low.
   Function: `dc_operating_point`.
2. **Electronic efficiency and magnetic-field ratio** (step ii): η_e = η_overall/η_circuit (η_circuit 0.9 in the example; typical 0.90–0.95
   below 3 GHz, 0.70–0.80 at 9 GHz, 0.50–0.60 at 24 GHz, §15.7.2). Invert eq-carter-15.49 → B_z/B_0 = (3−η_e)/(2(1−η_e)).
   Then V_T/V_0 = 2B_z/B_0 − 1 (eq-carter-15.40). Cathode back-bombardment is neglected here (so η_e is optimistic).
   Functions: `b_ratio_from_electronic_efficiency`, `threshold_voltage_ratio`.
3. **Characteristic voltage and cut-off voltage** (step iii): assume V_a/V_T = 1 (Figure 15.27, fig-carter-15.27). V_0 = V_a/(V_T/V_0)
   and V_H = V_0 (B_z/B_0)² (eq-carter-15.25 at the anode). Function: `cutoff_voltage_from_ratio`.
4. **Anode radius vs number of vanes** (step iv): eq-carter-15.146, r_a = √(2(e/m0)V0)/(2ω)·N_v. This is eq-carter-15.22 with
   ω_s = 2ω/N_v. Function: `anode_radius`.
5. **Cathode radius from the hub criterion** (step iv): choose the modified Slater factor R′ ≈ 2 (eq-carter-15.154, empirical) and
   solve for r_c with V_a/V_H from step 3 (closed form: k = R′/(N_v√(1−V_a/V_H)), r_c = r_a(1−k)/(1+k)). Rationale and the planar
   derivation are in `carter_ch15e_slater_hub_criterion.md` (eq-carter-15.147 … 15.153). Function: `cathode_radius_for_slater`.
6. **Anode length**: L_a = 0.16 λ (chosen "since this is an exceptionally high-powered tube"; must stay ≪ λ to avoid longitudinal modes).
   Book quotes 53 mm (0.16 λ = 52.4 mm at 915 MHz).
7. **Cathode current density**: if 75 % of the emitted electrons return to the cathode the emission current is 4 I_a;
   J_c = 4 I_a/(2π r_c L_a) (the text states the 4× rule; the area expression is Inference). Function: `cathode_current_density`.
8. **Vane-tip temperature** (CW high power is limited by this, not by J_c): P_a = P_dc − P_rf (eq-carter-15.155),
   T_v = P_a L_th/(κ A_v) + T_r (eq-carter-15.156), κ = 401 W m⁻¹ K⁻¹ (Cu), T_r = 293 K, L_th = 10 mm effective thermal path to
   water channels in the vanes, vane thickness t ≈ 0.5 × pitch (chosen t = 12 mm for a 20 mm pitch). The text does not write A_v;
   **Inference:** A_v = N_v·t·L_a reproduces Table 15.5's T_v column to 0.3 % (note T_v−T_r ∝ 1/N_v). Functions: `anode_dissipation`,
   `vane_area`, `vane_tip_temperature`.
9. **Choice of N_v** (Table 15.5, tbl-carter-15.5): tabulate r_a, r_c, J_c, T_v for N_v = 8…24 and take the *smallest* N_v that meets
   the vane-tip limit (design limit 500 °C = 773 K; OFHC copper recrystallises above 700 °C; local hot spots motivate the margin),
   since fewer vanes means better π/(π−1) mode separation. Result 14 vanes (T_v = 764 K; 12 vanes 842 K fails). J_c ≤ 0.59 A/cm² is
   "comfortably within" thoriated tungsten; ~14 kW back-bombardment power is anticipated, hence thoriated tungsten (the experimental
   tube used a directly heated pure-tungsten wire, preheated 1870 °C, run 2100 °C, water-cooled terminals). Function: `minimum_vane_number`.
10. **Magnetic field** (step v): B_0 from eq-carter-15.23 (with the chosen r_a, r_c), B_z = (B_z/B_0)·B_0. Case study B_0 = 0.019 T, B_z = 0.121 T.
    Check B_z is below soft-iron saturation (§19.4.1) and that ω_c/ω (3.7 in the case) is far from 1 (text: ≥ 20 % separation desirable).
    Function: `characteristic_field`, `cyclotron_to_operating_frequency`. A more exact variant keeps V_a = V_T with V_0 recomputed from the
    rounded geometry: `field_for_threshold` (gives 6.4 and 0.121 T as in Table 15.6).
11. **π−1 threshold check** (step vi): evaluate V_0 and B_0 with n = N_v/2 − 1 (same ω) and apply eq-carter-15.40; require V_T(π−1) well
    above V_a (50.6 kV vs 44.0 kV). Function: `threshold_voltage_mode`.
12. **Everything else is not designed analytically**: coaxial anode properties (Y_0, Q_U), output power and efficiency come from a
    rigid-spoke simulation with zero-order hub (Table 15.6, tbl-carter-15.6; other units, §15.6).
`design_from_specs(...)` chains steps 1–8, 10–11 and returns a `MagnetronDesign`; `vane_number_table` + `minimum_vane_number` do step 9.

## Results
Dimensionless groups (§15.7.1): eq-carter-15.143 `v = ηV_a/(r_a²ω_s²)` (= V_a/2V_0), eq-carter-15.144 `b = ηB_z/ω_s = ω_c/ω_s`,
eq-carter-15.145 `i = ηI_a/(ε0 r_a³ ω_s³)`; see `carter_ch15e_dimensionless_scaling.md`.
Design relations: eq-carter-15.146 (anode radius), eq-carter-15.154 (modified Slater factor), eq-carter-15.155/15.156 (thermal).
Case-study results are in the worked example (ex-carter-15.7.3) and the tables (tbl-carter-15.5, tbl-carter-15.6).

**Free design choices vs derived**
| Free (chosen) | Derived |
|---|---|
| η_overall, Z_dc, η_circuit, V_a/V_T, R′ (≈2), L_a/λ, t, L_th, T_r, cooling, N_v, cathode return fraction, material | P_dc, V_a, I_a, η_e, B_z/B_0, V_T/V_0, V_0, V_H, r_a, r_c, B_0, B_z, J_c, P_a, T_v, ω_c/ω, V_T(π−1) |
Note that r_a is fixed by (f, V_0, N_v) alone — the Slater factor and the thermal limit decide r_c and N_v, not r_a.

## Applicability and limits
* Source-stated: valid as a *conceptual* design for CW vane magnetrons near threshold; efficiency estimate (15.49) ignores cathode
  back-bombardment and RF anode heating beyond circuit efficiency; the Slater factor target (≈2) is empirical; unexplained
  behaviour, batch-to-batch differences, twinning, power-supply impedance and residual gas are listed in §15.7.4; cooker magnetrons
  need a cathode filter box; **CW magnetrons are difficult to scale above 2.45 GHz** (private communication, Osepchuk 2016).
* Source-stated limits used in the procedure: anode length ≪ λ; V_T(π−1) comfortably > V_a; ω_c ≥ 20 % away from ω; B_z < saturation
  of soft iron; T_v ≤ 773 K (700 °C hard limit); J_c within thoriated-tungsten capability (no numerical J_c limit is given).
* Table 15.4 gives overall efficiencies of CW tubes as 80–90 % (0.9 GHz) and 65–70 % (2.45 GHz); 5.8 GHz is outside the table.
* Source inconsistency: step (i) says 80 % efficiency, but 44.0 kV/15.2 A follow from **75 %** (= 0.9 × η_e at B_z/B_0 = 6.5);
  see Open questions.

## Application to 5.8 GHz — **Inference** (not in the book)
* Exact similarity (§15.7.1): at fixed N_v and fixed v, b, i all lengths ∝ 1/f, V_0, V_a, I_a, Z_dc and P stay the same, B ∝ f,
  J_c ∝ f², (T_v − T_r) ∝ f. Going from 0.915 to 5.8 GHz (×6.34): 14-vane tube has r_a ≈ 6.9 mm, r_c ≈ 4.9 mm, L_a ≈ 8.3 mm,
  B_z ≈ 0.77 T, J_c ≈ 24 A/cm² and, for the *same* 500 kW, T_v ≫ melting — i.e. the 500 kW tube cannot be scaled to 5.8 GHz.
  Holding the limits instead: P_max ∝ f⁻² for a fixed J_c limit (500 kW → ≈12 kW) and P_max ∝ f⁻¹ for the thermal limit with
  fixed N_v (→ ≈79 kW) — the 10–100 kW range is reached only if J_c in the tens of A/cm² and 6–7 mm anode radii are acceptable.
  Functions: `geometric_scaling_factors`, `power_scaling_limits`.
* Running the algorithm directly at 5.8 GHz (η_overall 0.70, η_circuit 0.85, Z_dc 3 kΩ, t and L_th scaled by 915 MHz/5.8 GHz):
  thermal-limited P_max (T_v = 773 K) ≈ 36 / 54 / 62 / 71 / 89 kW for N_v = 8 / 12 / 14 / 16 / 20 (∝ N_v), with J_c ≈ 27 → 9 A/cm²,
  B_z ≈ 0.9 → 0.67 T and r_a ≈ 2.2 → 6.8 mm. The thermal limit therefore favours *more* vanes and the π−1 margin favours *fewer*
  (the margin V_T(π−1)/V_a ≈ 1.15 for N_v = 14, independent of f, 1.29 for N_v = 8 and 1.10 for N_v = 20); at f = 5.8 GHz the
  fields (≈0.7 T) and cathode loading are the practical pushers. These are model outputs of the Carter procedure, not validated tube data.
* Numbers of the book's own η_circuit table (70–80 % at 9 GHz) suggest ≈ 0.80–0.85 at 5.8 GHz; this interpolation is Inference.

## Numbers worth remembering
* Case study (ex-carter-15.7.3): P_out 500 kW, f 915 MHz, Z_dc 2.9 kΩ, V_a 44.0 kV, I_a 15.2 A, B_z/B_0 6.5, V_T/V_0 12.0, V_0 3.7 kV,
  V_H 155 kV, N_v 14, r_a 44.0 mm, r_c 31.3 mm, L_a 53 mm, t 12 mm, pitch 20 mm, T_v 764 K, J_c 0.59 A/cm², B_0 0.019 T,
  B_z 0.121 T, ω_c/ω 3.7, V_T(π−1) 50.6 kV (tbl-carter-15.5, tbl-carter-15.6).
* Typical circuit efficiencies: 90–95 % (≤ 3 GHz), 70–80 % (9 GHz), 50–60 % (24 GHz).
* Cu κ = 401 W m⁻¹ K⁻¹; vane-tip design limit 773 K; recrystallisation 973 K.
* Measured Shibata tube (Table 15.6): 421 kW at 44 kV, 16 A, 0.10 T, η 72.5 %; Carter's simulation of the coaxial-anode version: 510 kW, 81 %.

## Linked assets
eq-carter-15.143, 15.144, 15.145, 15.146, 15.154, 15.155, 15.156 (and 15.147–15.153 via the Slater note); eq-carter-15.22, 15.23, 15.25, 15.40,
15.49 (other units); tbl-carter-15.4, tbl-carter-15.5, tbl-carter-15.6; ex-carter-15.7.3; fig-carter-15.27; sec-carter-15.7.1–15.7.4.
Code: `analytical_models/magnetron_theory/carter_ch15e.py`; tests: `literature/benchmarks/tests/test_carter_ch15e.py`.
Mathcad: the case study is "Worksheet 15.4" ("WS 15.4 Magnetron Design Sheet", Appendix, printed p. 790); online only, not in the PDF.

## Open questions, ambiguities, suspected errata in the source
1. Step (i) states "efficiency 80 %" but 80 % with Z_dc = 2.9 kΩ and 500 kW gives 42.6 kV and 14.7 A; 44.0 kV and 15.2 A require
   η = 75 %. Step (ii) with η_circuit = 0.9 and B_z/B_0 = 6.5 from (15.49) also corresponds to η = 0.75, and V_a I_a = 668 kW is
   consistent with 500 kW/0.75. The code uses 0.75 and the test records the 80 % inconsistency.
2. Eq. (15.154) as printed has (r_c − r_a)/(r_c + r_a), negative for r_c < r_a; (15.151)–(15.153) give (r_a − r_c)/(r_a + r_c). The
   case study (R′ ≈ 2, r_c = 31.3 mm for N_v = 14) only works with the positive form.
3. V_0 is quoted as 3.7 kV (and the cut-off as 155 kV = 3.667 × 6.5² kV, i.e. V_0 = 44/12), while the r_a column of Table 15.5 fits V_0 ≈ 3.715 kV.
   The case study propagates these roundings; tolerances in the benchmark absorb them.
4. Table 15.6: B_z/B_0 = 6.4, V_T/V_0 = 11.9 (calculated) differ from the design values 6.5/12.0 — they correspond to V_a = V_T with V_0 from the rounded geometry (3.712 kV).
5. Table 15.6: P_rf/(V_a I_a) = 76 % (calculated) and 60 % (measured), but η_O is listed as 81 % and 72.5 %; the definition of η_O
   there (electronic? at another operating point?) is not given. Y_0 = 0.47 Ω⁻¹ is not defined on these pages.
6. "ω_c/ω = 3.7 … much greater than the 20 % which is desirable" — the 20 % criterion is not derived; ω_c/ω_s = 26 for the π-mode wave.
7. The text uses ω for the oscillation (π-mode) angular frequency in (15.146) without defining it on these pages; the numbers confirm
   ω = 2πf and ω_s = 2ω/N_v.
8. In step vi the π−1 threshold is computed with the same ω; the real π−1 mode frequency differs (mode-separation theory is in other units).
