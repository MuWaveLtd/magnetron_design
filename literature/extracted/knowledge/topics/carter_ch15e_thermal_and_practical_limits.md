# Thermal, cathode and practical limits of the CW design; "Other considerations" (Carter §15.7.3 iv–vi, §15.7.4)
Sources: sec-carter-15.7.3 (iv)–(vi), sec-carter-15.7.4, eqs. (15.155)–(15.156) — printed pp. 622–624 (PDF 658–659)      Priority: Core      Status: verified

## Role in the 5.8 GHz / 10–100 kW CW design model
These are the only quantitative power-limit statements in Carter's design section: at very high CW power the vane tip temperature, not the
cathode current density, sets the maximum power; other items list non-analytical limits (magnet, π−1 threshold, cyclotron-frequency separation, unexplained behaviour).
They define the "how high can the power be pushed" constraints in the project's model.

## Starting assumptions
* Anode heat = DC input minus RF output (eq-carter-15.155); cathode back-bombardment power neglected; heat flows one-dimensionally through the vane copper
  over an effective path L_th to a water channel at temperature T_r; vane cross-section A_v normal to heat flow; κ = 401 W m⁻¹ K⁻¹.

## Derivation outline
1. P_a = P_dc − P_rf (15.155).
2. One-dimensional conduction ΔT = P_a L_th/(κ A_v) ⇒ T_v = ΔT + T_r (15.156).
3. Vane thickness t chosen so t/pitch ≈ 0.5 (pitch = 2πr_a/N_v ≈ 20 mm ⇒ t = 12 mm); water channels must be embedded in the vanes; L_th = 10 mm; T_r = 293 K.
4. Tabulate T_v and J_c against N_v (Table 15.5); choose the smallest N_v keeping T_v under 773 K (500 °C); hard limit 700 °C (OFHC copper recrystallisation).
5. Check B_z against soft-iron saturation, ω_c/ω separation (≥ 20 % desirable; case: 3.7), V_T(π−1) vs V_a (50.6 kV vs 44.0 kV).

## Results
$$P_a=P_{dc}-P_{rf}\quad(15.155),\qquad T_v=P_a\,\frac{L_{th}}{\kappa A_v}+T_r\quad(15.156)$$
Cathode: 75 % electron return ⇒ I_cathode = 4 I_a; J_c = 0.59 A/cm² at N_v = 14 is "comfortably within the capability" of thoriated tungsten; back-bombardment ≈ 14 kW
anticipated ⇒ thoriated tungsten preferred (the experimental tube: pure-tungsten wire, pre-heated 1870 °C, operated 2100 °C, water-cooled terminals).
Magnet: B_z = 0.121 T < saturation of soft iron (Section 19.4.1), no field non-uniformity problem; the experimental tube used a solenoid.

## Applicability and limits
* Source: "In a very high-power CW magnetron the design is limited by the maximum temperature of the vane tips rather than by the cathode current density."
  The 1-D model ignores anode heat from the end-spaces and strap, non-uniform heat deposition (power dissipated at vane tips, not spread over A_v), and coolant film resistance.
* §15.7.4 (source facts): the analysis uses simplifying assumptions; tubes may not behave as expected for reasons "not understood" (twinning §15.4.4 is one example);
  batch-to-batch manufacturing differences and operating history matter; suspected causes: cathode primary/secondary emission variations, heater resistance changes,
  higher-order resonances of anode/end spaces, power-supply (external) impedance, residual gas; fixed by empirical fixes; cooker magnetrons need a filter box on the cathode
  to control the anode–cathode impedance; it is difficult to scale CW magnetrons above 2.45 GHz (private communication, ref. 69).
* Inference: since T_v − T_r ∝ P_a/(N_v t L_a/L_th) and the geometry scales as 1/f, the power ceiling at 5.8 GHz is dominated by vane-tip heat flux (thin vanes ≈ 2 mm) and by J_c ∝ f² —
  see `carter_ch15e_design_procedure.md` for numbers; the 773 K limit with thoriated-tungsten-level J_c is a first estimate, not a validated limit. No numerical J_c limit is given in the text.

## Numbers worth remembering
κ_Cu 401 W m⁻¹ K⁻¹; T_r 293 K; L_th 10 mm; t 12 mm; vane-tip limit 773 K (design), 973 K (recrystallisation); P_a = 166.7–168.8 kW at 500 kW/75 %; T_v(N_v=14) = 764 K; (T_v−T_r)·N_v ≈ 6593 K in Table 15.5.

## Linked assets
eq-carter-15.155, eq-carter-15.156; tbl-carter-15.5; ex-carter-15.7.3; sec-carter-15.7.4; code `anode_dissipation`, `vane_area`, `vane_tip_temperature`, `cathode_current_density`, `minimum_vane_number`.

## Open questions, ambiguities, suspected errata in the source
* A_v is described only in words ("total cross-sectional area of the vanes normal to the heat flow"); N_v t L_a reproduces Table 15.5 (Inference).
* Text says the thermal path distance "L_th" is "10 mm" as an *effective* path chosen by assumption; no heat-flow model is given for the coaxial anode or straps.
* Whether P_rf in (15.155) is the RF output (circuit-loss included) or the electronic RF power is not stated; the case study uses P_rf = P_out.
* "ω_c/ω = 3.7 … difference much greater than 20 %" — origin of the 20 % criterion not given.
