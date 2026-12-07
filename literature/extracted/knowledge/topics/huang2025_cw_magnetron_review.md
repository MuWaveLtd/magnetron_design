# Huang, Yang, Shinohara (2025) — *Continuous Wave Magnetron Technologies* (review)

**Source:** *Microwave* 2026, 2, 3 (published 31 Dec 2025), 22 pp., CC BY. PDF: `literature/pdfs/Huang_2025_Continuous_Wave_Magnetron_Technologies.pdf`.
**Status:** extracted from the text layer and rendered Tables 2 and 3; single reader. **Review paper**: every number below is the authors' report of work cited from other papers (cited refs not checked here).
**Data:** `literature/benchmarks/reference_data/tbl-huang2025-2.csv`, `tbl-huang2025-3.csv` (injection locking and power combining).

## What it is — and is not
A review of **control** of CW magnetrons: injection locking, phase locking, power combining, phased arrays for wireless power transfer and accelerator RF. It contains **no anode, cathode, resonator or thermal design
data and no equations for geometry.** Its value for this project is as a map of what exists commercially and what power each band has actually reached.

## The anchor for the 5.8 GHz question (PDF p. 12)
> "The highest reported output powers for single CW magnetrons in the three principal ISM bands used for microwave heating are approximately **300 kW (L-band), 30 kW (S-band), and 1 kW (C-band)**, respectively [68,85]."

L-band = 915 MHz, S-band = 2.45 GHz, C-band = 5.8 GHz (the ISM bands). So the reported single-tube CW ceiling at 5.8 GHz is about **1 kW**, versus the project's 10–100 kW target. The scaling is roughly 300 : 30 : 1 for 0.915 : 2.45 : 5.8 GHz.
Cross-check against the §15.7 similarity scaling noted in `carter_ch15e_dimensionless_scaling.md` (P ∝ f⁻² at a fixed cathode-loading limit, P ∝ f⁻¹ at a fixed thermal limit): 300 kW × (0.915/2.45)² = 42 kW (S-band) and × (0.915/5.8)² = 7.5 kW (C-band); the reported 30 kW and 1 kW fall **below** both, i.e. the real tubes are limited by more than those two mechanisms
(Inference; the review does not explain the scaling, and Carter §15.7.4 says only that CW magnetrons "have been found difficult to scale" above 2.45 GHz).

## 5.8 GHz hardware in the review
| Item | Value | PDF p. |
|---|---|---|
| Panasonic M5802 (5.8 GHz CW magnetron) | 752–768 W / 324–344 W (two conditions, not explained); injection-locked at 10 W (and up to 300 W in Table 2 row [11]) | 9, 10 |
| 5.8 GHz phase-locked system [11] | phase fluctuation ±2.5° open-loop → ±0.5° with PLL | 7 |
| 4-way 5.8 GHz waveguide power combiner [11] (M5802, each adjustable below 360 W) | 1.2 kW total, combining efficiency 95–97.7 % | 13–14 |
| 5.8 GHz 4-element injection-locked array [84] | 1637 W maximum | 11, 15 |
| 5.8 GHz 4-element PCM array with slot antenna [12] | 1304 W output, 142 W DC received at 5 m | 14 |

**No 5.8 GHz CW tube above about 0.4 kW per tube appears in the review**; kilowatt-level 5.8 GHz power is reached by combining.

## Other facts relevant to the model
* CW magnetron DC-to-RF efficiency typically **> 80 %** in heating applications (p. 1); "> 70 %" quoted for SPS candidates (p. 2); per-unit powers "typically 1–100 kW" (p. 1) — a general statement, not specific to 5.8 GHz.
* Limiting factors the authors name: frequency instability, phase noise and **cathode lifetime from thermionic emitter degradation** (p. 1). Cold-cathode technology is suggested to extend life beyond 40 000 h (p. 17).
* High-power CW reference points in the review (all 2.45 GHz unless stated): 15 kW and 20 kW Nanjing Sanle tubes (Table 2, 3), 20 kW at 19.1 kW output with 3 W injection (record low injected power), 704 MHz / 440 kW CW magnetron on a superconducting cavity (p. 9), combining to 25 kW (2 × 12–14 kW, 95 %) and 60 kW (4 × 20 kW, 91.5 %).
* Combining at 5.8 GHz reaches ≥ 95 % efficiency, so **power combining is the demonstrated route to higher power at 5.8 GHz** in the literature reviewed.

## Limits of this source for the model
Nothing in it validates geometry, efficiency vs field, thermal limits or cathode loading at 5.8 GHz. It cannot say whether a single 10–100 kW 5.8 GHz CW tube is physically possible, only that none is reported here.
The "300 / 30 / 1 kW" claim is cited to [68,85]; the underlying references should be located before it is used as a hard anchor.

## Not extracted
Injection-locking Table 1 (small oven-magnetron locking experiments), Sections 2–3 control-loop detail, phased-array and filter-box figures (Figs. 1–13).
