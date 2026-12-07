# Space-charge hub depth: Slater ratio and the Modified Slater Factor (cathode radius criterion)
Sources: sec-carter-15.7.3 step iv, eqs. (15.147)–(15.154) — printed pp. 621–623 (PDF 656–658)      Priority: Core      Status: verified

## Role in the 5.8 GHz / 10–100 kW CW design model
Given r_a (fixed by f, V_0, N_v via eq-carter-15.146) this is the only criterion in Carter's procedure that sets the **cathode radius**
(hence r_a/r_c, B_0 and J_c). It encodes how close the space-charge hub surface must be to the vanes so that the π-mode RF field at
the hub is stronger than the π−1 field. The target R′ ≈ 2 is empirical ("experience suggests about 2 for a wide range of designs").

## Starting assumptions
* The RF field of a planar and a cylindrical magnetron are similar, so the criterion is derived for the planar geometry (anode at distance h
  from the cathode, hub surface at height d above the cathode, anode pitch p, π-mode) and carried over to the cylinder by an ad hoc map.
* Planar π-mode tangential RF field E_x(x, y) from eq-carter-15.11 (other unit) decays towards the cathode as sinh(πy/p) in the π-mode.
* Hub depth follows the Hull cut-off relations (eq-carter-15.149 comes from eliminating B_z between eq-carter-8.12 and eq-carter-8.25).
* Physical reasoning (source): if the hub is shallow (d/h small) the gap between hub and anode is large and the π-mode field at the hub is weaker than
  that of the π−1 mode ⇒ risk of π−1 excitation; if d/h is large the DC potential between hub and anode is small and efficiency is low.

## Derivation outline
1. π-mode field ratio between hub surface (y = d) and anode (y = h): eq-carter-15.147, sinh ratio ≈ exp(π(d−h)/p), exponential valid for d/p > 2.
2. Define the Slater ratio R = −ln|E_x(x,d)/E_x(x,h)| = π(h−d)/p (eq-carter-15.148): the e-fold attenuation of the π-mode field across the hub–anode gap.
   Empirical evidence is expected to give the best R.
3. Eliminating B_z from the planar Hull cut-off relations gives V_a/V_H = (d/h)(2 − d/h) (eq-carter-15.149) — the *inaccessible* d is replaced by
   the measurable V_a/V_H. Solving: d/h = 1 − √(1 − V_a/V_H) (eq-carter-15.150).
4. Substituting: R = (πh/p)√(1 − V_a/V_H) (eq-carter-15.151).
5. No closed form exists for the cylinder; take h = r_a − r_c (eq-carter-15.152) and p = π(r_a + r_c)/N_v (eq-carter-15.153) — p is the mean circumference per vane, not
   the anode pitch. Result: Modified Slater Factor R′ (eq-carter-15.154).
6. Design use: with V_a/V_H = (2B_z/B_0 − 1)/(B_z/B_0)² (from V_a = V_T and eq-carter-15.40, 15.25) fixed by the efficiency choice, R′ = 2 fixes r_c/r_a for each N_v.
   In the case study V_a/V_H = 44/155 = 0.284, √(1−0.284) = 0.846, e.g. N_v = 14 ⇒ (r_a−r_c)/(r_a+r_c) = 0.169 ⇒ r_c/r_a = 0.711.

## Results
$$\frac{E_x(x,d)}{E_x(x,h)}=\frac{\sinh(\pi d/p)}{\sinh(\pi h/p)}\approx\exp\!\big(\pi(d-h)/p\big)\quad\text{(15.147)},\qquad R=-\ln\left|\frac{E_x(x,d)}{E_x(x,h)}\right|=\frac{\pi(h-d)}{p}\quad\text{(15.148)}$$
$$\frac{V_a}{V_H}=\frac{d}{h}\Big(2-\frac{d}{h}\Big)\ (15.149),\qquad \frac{d}{h}=1-\sqrt{1-\frac{V_a}{V_H}}\ (15.150),\qquad R=\frac{\pi h}{p}\sqrt{1-\frac{V_a}{V_H}}\ (15.151)$$
$$h=r_a-r_c\ (15.152),\qquad p=\frac{\pi(r_a+r_c)}{N_v}\ (15.153),\qquad R'=N_v\Big(\frac{r_c-r_a}{r_c+r_a}\Big)\sqrt{1-\frac{V_a}{V_H}}\ \text{(15.154, as printed)}$$
Printed sign in (15.154) appears wrong; the implemented form is R′ = N_v (r_a−r_c)/(r_a+r_c)·√(1−V_a/V_H) (positive). Closed-form inversion for design (derived):
r_c = r_a(1−k)/(1+k), k = R′/(N_v √(1−V_a/V_H)).

## Applicability and limits
* d/p > 2 for the exponential form (15.147); the planar-to-cylinder mapping is heuristic; N_v enters directly, so R′ ≈ 2 gets harder with more vanes (k < 1 needed: N_v √(1−V_a/V_H) > R′).
* V_a/V_H is used at the operating point on the Hull cut-off parabola scaling; V_a/V_H → 1 means hub touching anode (R′ → 0).
* Not a first-principles stability criterion for π-mode preference; no π−1 mode field is computed. Pulsed/relativistic tubes not considered.
* Inference: R′ ≈ 2 independent of frequency (dimensionless), so it transfers unchanged to 5.8 GHz; but it means r_c/r_a ∈ (0.54 … 0.77) for N_v = 8–18 at V_a/V_H = 0.28.
  Shibata's real tube (r_c 27.7 mm, ra 44 mm, N_v 14) would have R′ ≈ 2.7 by this formula (Inference, from Table 15.6 numbers).

## Numbers worth remembering
R′ ≈ 2 (typical); d/p > 2; V_a/V_H = 0.284 and r_c/r_a = 0.711 (N_v = 14) in the case study; Table 15.5 column r_c (tbl-carter-15.5) follows from R′ = 2.

## Linked assets
eq-carter-15.147 … 15.154; eq-carter-15.146 (r_a), eq-carter-15.11 (planar π-mode field), eq-carter-8.12, eq-carter-8.25 (planar cut-off), eq-carter-15.25, eq-carter-15.40;
tbl-carter-15.5; ex-carter-15.7.3; code `slater_ratio_planar`, `modified_slater_factor`, `cathode_radius_for_slater`.

## Open questions, ambiguities, suspected errata in the source
* (15.154) sign (see above). The text says "Making use of (15.146) and (15.154) we can tabulate the anode and cathode radii" without giving the inversion; the inversion above reproduces Table 15.5 (r_c to 0.9 % with V_0 = 3.667 kV, 0.2 % with the table-implied 3.715 kV).
* It is not stated whether the d in "d/h" (hub depth above the cathode) is the thickness of the hub (yes in the formulas: the hub fills 0…d) — Inference from (15.147)/(15.150).
* The symbol "x" in E_x(x,y) is the direction along the planar anode (tangential), y the distance from the cathode: Inference.
