# Vyas et al. (2015) — strap-and-vane synthesis method for a CW magnetron

**Source:** S. K. Vyas, S. Maurya, R. K. Verma, V. P. Singh, "Synthesis and Simulation Studies of a 10-kW 2.45-GHz CW Magnetron",
*IEEE Trans. Plasma Sci.* 43(10), 3615–3619, Oct. 2015 (PDF pp. 1–5 = journal pp. 3615–3619).
**Status:** equations and tables read from the rendered page images (single reader). Code and tests: `analytical_models/magnetron_theory/vyas2015.py`,
`literature/benchmarks/tests/test_vyas2015.py`. Data: `literature/benchmarks/reference_data/tbl-vyas2015-I…IV.csv`, `worked_examples/ex-vyas2015-10kW.json`.

## Why this paper matters
It is the only paper in the repo that goes from *specification → initial dimensions → cold-test measurement → PIC power* for a CW vane magnetron, and it gives
**measured** cold-test results. Its design equations are the Collins (1948) empirical set, so they are a genuinely different route from Carter §15.7, and the
two can be cross-checked. Limits: 2.45 GHz, 10 kW, N = 10 only; the dimensionless constants come from curves (Fig. 2) with no closed form; PIC predicted power
(10.98 kW), not a measured tube output.

## Units
Paper uses **B in gauss, V in volts, I in amperes, ra, rc, h, λ in centimetres, N any integer**. The Python module takes/returns SI except the `*_gauss` helpers.

## Equations (printed p. 3615–3616)

### eq-vyas2015-1 — magnetic field
$$B = b\,\frac{42\,400}{\lambda N\,(1-\sigma^2)}$$

### eq-vyas2015-2 — anode radius
$$r_a = \lambda\,\frac{N}{6320}\sqrt{\frac{V}{v}}$$

### eq-vyas2015-3 — cathode radius
$$r_c = \frac{\lambda N \sigma\sqrt{V/v}}{6320}$$

### eq-vyas2015-4 — anode height
$$h = 2.39\,\lambda\,\frac{N}{A}\left(\frac{I}{i}\right)\left(\frac{v}{V}\right)$$

### eq-vyas2015-5 — cathode/anode radius ratio
$$\sigma=\frac{r_c}{r_a}\approx\frac{N-4}{N+4}\approx 0.85-\frac{3.83}{N}$$

### eq-vyas2015-6 — total efficiency
$$\eta_t=\eta_e\,\eta_c$$

### eq-vyas2015-7 — electronic efficiency
$$\eta_e=\frac{2B/B_0-2}{2B/B_0-1}$$

### eq-vyas2015-8 — characteristic field
$$B_0=\frac{21\,200}{n\lambda\,(1-r_c^2/r_a^2)}$$
`n = N/2` in the π mode.

### eq-vyas2015-9 — normalised vane/strap dimensions (fitted to a 1 kW, 2.45 GHz CW tube)
$$l_{eg(min)}=0.057\lambda,\; W_s=0.0118\lambda,\; h_s=0.0066\lambda,\; r_{mis}=r_a+0.025\lambda,\; r_{mos}=r_a+0.044\lambda,\; l_v=0.11\lambda,\; t_v=\frac{0.64\cdot 2\pi r_a}{N}$$

### eq-vyas2015-10 — circuit quantities from the cold test (printed p. 3618)
$$Q_l=\frac{f_0}{\Delta f},\quad Q_0=Q_l(1+\beta),\quad Q_{ext}=\frac{Q_0}{\beta},\quad \eta_c=\frac{Q_l}{Q_{ext}}$$

Symbols: `b, σ, v, i, A` constants (read from Fig. 2 / eq. 5); `v` ≈ V_T/V₀ (see check below), `b` ≈ B/B₀ (eq. 1 and 8 imply B = b·B₀); `η_t, η_e, η_c` total, electronic, circuit efficiency;
`l_eg(min)` end-gap length, `W_s` strap width, `h_s` strap height (text calls it "mean inner strap radius"; Fig. 1 labels it strap thickness), `r_mis, r_mos` mean inner/outer strap radius, `l_v, t_v` vane length/thickness.

## Procedure as executed in the paper (Sec. II, printed p. 3616–3617)
Inputs: 10 kW, 2.45 GHz, η_t = 75 %, N = 10 ("to minimise mode competition and ease of fabrication"), Z_dc = 11.5 kΩ (Table II), η_c ≈ 85 %.
1. V = 12.7 kV, I = 1.1 A (printed; see discrepancy 3). 2. η_e = η_t/η_c = 0.88 → B/B₀ = 4.66 (eq. 7). 3. From Fig. 2: v = 8.0, b = 4.55, A = 0.467, i = 0.39.
4. Eqs. (1)–(5), (9) → Table III: r_a 7.73, r_c 3.40, h 11.14, l_v 13.5 mm, B 1931 G. 5. CST eigenmode: π-mode 2.346 GHz (−4 %) → after a few iterations 2.476 GHz;
double-ring strap, π-mode separation from the next mode **1.5 GHz** (Fig. 3b). 6. Cold test: Table IV. 7. PIC at 12.7 kV, 0.19 T: spokes = 5 (π mode, N = 10), hot f_π = 2.466 GHz,
I_a = 1.21 A, **P = 10.98 kW, η = 71.45 %** (= 10.98/(12.7×1.21) ✓).

## Data transcribed
* **Table I** (18 operating tubes, 0.655–9.4 GHz, P from 15 W to 3 MW): `tbl-vyas2015-I.csv` — the basis of the Fig. 2(a,b) curves for `v` and `b`.
* **Table II** (commercial 1–30 kW, 2.45 GHz CW tubes: Z_dc 5–13 kΩ, η_t 61–74 %): `tbl-vyas2015-II.csv`.
* **Table III** synthesised vs simulation-finalised dimensions; **Table IV** simulated vs measured cold test (f_π 2.476 vs 2.445 GHz, Q_l 206 vs 163, Q_0 1839 vs 1414, η_c 88.9 vs 88.5 %).
* Fig. 2(c,d) (`A` vs N, `i` vs Z_dc) and Fig. 3, 6: **not digitised.** Only the single operating-point values are recorded (A = 0.467, i = 0.39).

## Independent cross-checks (all in the test file)
| Check | Result |
|---|---|
| Eq. 2 vs Carter 15.146 (`V₀ = V/v`) | agree to 0.5 % (Vyas constant 6320 vs exact ≈ 6352) |
| Eq. 8 vs Carter 15.23 | agree to 1.0 % (Vyas constant 21200 vs exact 21419) |
| Table I `v` vs Carter 15.40 `V_T/V₀ = 2B/B₀ − 1` | all 15 rows with 2 ≤ B/B₀ ≤ 8 within 18 %; median ratio 1.02 → `v` is effectively V_T/V₀ |
| Eq. 1 + eq. 8 | B = b·B₀ identically |
| PIC efficiency | 10.98 kW / (12.7 kV × 1.21 A) = 71.45 % ✓ |
| Table III `r_a`, `h`, `l_v`, `B` | reproduced to 0.2–0.5 % (B only with σ = (N−4)/(N+4)) |

## Discrepancies and ambiguities
1. **Electronic efficiency differs from Carter.** Eq. (7) = 1 − V₀/V_T; Carter (15.49) = 1 − 2V₀/V_T (radial energy of the impacting electron = tangential energy). At B/B₀ = 4.66, Vyas gives η_e = 0.88, Carter 0.76. Conversely η_e = 0.88 needs B/B₀ = 4.67 (Vyas) vs 8.83 (Carter). **This changes the required field by almost a factor of two and has to be resolved before the model is trusted.** Carter §15.2.4 itself says the validity of (15.47) "can be examined using the models in §15.6".
2. **σ and r_c.** Eq. (5) gives σ = 0.467 (linear form) or 0.429 ((N−4)/(N+4)) for N = 10; Table III's r_c/r_a = 3.40/7.73 = 0.440. B = 1931 G reproduces only with 0.429, r_c = 3.40 mm with neither (3.31 / 3.60 mm). Fig. 2(c) shows both forms as curves.
3. **DC operating point.** The stated 75 % overall efficiency with Z_dc = 11.5 kΩ and 10 kW gives 12.38 kV and 1.08 A; the printed 12.7 kV and 1.1 A correspond to 71.6 % (and 13.97 kW input). The PIC efficiency (71.45 %) is consistent with the latter.
4. **Table IV.** With the printed VSWR(β), eq. (10) does not reproduce the printed Q₀ and Q_ext (e.g. simulated: Q_l(1+β) = 1959 vs 1839 printed). The η_c column agrees with 1 − Q_l/Q₀ to ~0.1 %. Experimental β is printed as 7.93 and simulated as 8.51; the Q values suggest these two may be swapped. Insertion-loss values (2.05 / 2.277 dB) are as printed.
5. **Table I** has duplicate B/B₀, b, v values in two unrelated rows (3.00 GHz N = 8 and 9.4 GHz N = 20: 2.26, 2.34, 3.39) and a 9.4 GHz row with P = 100 kW against V·I = 0.12 kW. Kept as printed.
6. **Eq. (9)** was fitted to a 1 kW tube; the paper applies it unchanged to 10 kW. `h_s` label inconsistent between text and Fig. 1.
7. **Validity.** One design (N = 10, 2.45 GHz). Frequency-domain simulation shifted the π mode by 5 % after synthesis, so the equations give starting dimensions only. The conclusion says thermal and DC-breakdown checks were still to be done.

## Use in the project
* A second, independent benchmark for the geometry step at 2.45 GHz (alongside Carter's 915 MHz case).
* Table II/I give measured Z_dc and efficiency ranges for 1–30 kW CW tubes.
* The 1.5 GHz π-mode separation (double ring strap) and Q values (Q_0 1414 measured, copper) are real numbers for how strapped 2.45 GHz anodes behave.
* Equations are **not** validated at 5.8 GHz.
