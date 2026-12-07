# Magnetron literature extraction

This folder is the searchable, source-linked literature layer for the magnetron project. It is **not** a qualified
engineering design or a substitute for specialist review, RF exposure controls, vacuum/electrical safety procedures,
or applicable regulatory approval.

## Efficient scope

**Carter, Chapter 15 — Magnetrons is the primary source and the sole core extraction scope.** Follow §§15.1–15.7
in order; see the [Chapter 15 reading map](knowledge/topics/carter_ch15_reading_map.md). Do not spend time
extracting unrelated chapters, decorative figures, or reproducing every equation in the source.

Use other literature only to resolve a specific dependency or contrast:

1. **Carter, Chapter 8 — Crossed-field electron flow:** prerequisite reference for concepts needed to interpret
   Chapter 15, such as cut-off and crossed-field electron motion. Do not extract the chapter independently.
2. **Carter, Chapters 3–4 — Resonators and slow-wave structures:** consult only when Chapter 15 relies on resonance,
   mode structure, coupling, or synchronous-wave concepts that need explanation.
3. **Benford, Swegle and Schamiloglu, Chapter 7 — Relativistic magnetrons and MILOs:** use only for a brief
   comparison with pulsed relativistic devices; do not treat their operating regimes or limits as CW predictions.
4. **Carter supporting chapters:** consult cooling, cathodes, magnets, and system integration only to clarify a
   limitation explicitly raised in Chapter 15.

## Low-overhead workflow

1. Read [extraction_method.md](extraction_method.md) and [CONVENTIONS.md](CONVENTIONS.md) once.
2. Reuse existing raw page text, crops, figure records, tables, and notes before extracting anything again. Check the
   original PDF page whenever an equation, figure caption, page mapping, or interpretation is uncertain.
3. Work sequentially through the core magnetron sections. Record a section's purpose, assumptions, key claims,
   limitations, and source page references. Capture a crop only when it materially supports a key claim.
4. Maintain one manifest fragment per chapter-range. Do not create duplicate crops, re-digitize a curve already
   captured, or write unit tests for an unimplemented or unreviewed model.
5. Run the manifest validator and focused document checks only after the relevant notes are stable. Keep source
   transcription, interpretation, and inference clearly distinguished.
6. Do not mark material `approved`; that status requires human sign-off.

## Existing work and review status

The [Carter §15.7 design-procedure notes](knowledge/topics/carter_ch15e_design_procedure.md) and associated
implementation and tests were produced before this scope was narrowed. The current benchmark suite passes, but a
passing test suite does **not** establish that the source interpretation is correct, the assumptions describe a
real tube, or any result is safe to use. Treat these files, along with other unmerged extraction artifacts, as
**unreviewed research drafts** until a subject-matter expert checks them against the cited pages and intended use.

## Carter Chapter 15 — current state

| Asset | File | Status |
|---|---|---|
| All 156 equations, LaTeX + symbols + page refs | [carter_ch15_equations.md](knowledge/equations/carter_ch15_equations.md) | 15.57–15.156 visually verified against crops; **15.1–15.56 transcribed, visual check pending** (algebra checks pass) |
| Equation-number to page index | [carter_ch15_equation_index.txt](knowledge/topics/carter_ch15_equation_index.txt) | complete, 156 IDs validated |
| 40 figures + 6 tables: captions, pages, crops, data pointers | [carter_ch15_figures_tables.md](knowledge/figures/carter_ch15_figures_tables.md) | all crops exist; 4 re-cropped and viewed, **the rest not yet visually reviewed**; no curve descriptions yet |
| Qualitative theory notes | [§15.2](knowledge/topics/carter_15_2_operating_principles.md), [§15.3–15.7](knowledge/topics/carter_15_3_to_15_7_models_and_limits.md), [reading map](knowledge/topics/carter_ch15_reading_map.md) | extracted, unreviewed |
| §15.7 design-procedure draft, code and tests | `knowledge/topics/carter_ch15e_*.md`, `analytical_models/magnetron_theory/carter_ch15e.py` | **unreviewed draft** from the stopped agent run; 25 tests pass but are not independent validation |

## Other papers (extracted so far)

| Source | File | Status |
|---|---|---|
| Vyas et al. 2015 — 10 kW 2.45 GHz CW strap-and-vane synthesis (equations 1–10, Tables I–IV, worked example, 16 tests) | [vyas2015_equations.md](knowledge/equations/vyas2015_equations.md), `analytical_models/magnetron_theory/vyas2015.py` | extracted + tested; **discrepancy with Carter's electronic-efficiency equation unresolved** (needs B/B0 4.7 vs 8.8 for η_e = 0.88) |
| Huang et al. 2025 — CW magnetron review (Tables 2, 3; **single-tube CW ceiling ≈ 1 kW at 5.8 GHz**, ≈ 30 kW at 2.45 GHz, ≈ 300 kW at 915 MHz) | [huang2025_cw_magnetron_review.md](knowledge/topics/huang2025_cw_magnetron_review.md) | extracted; claim is second-hand (cited to refs [68,85]) |
| Others (Brown 1980/81, Andreev, Kazakevich, Lau, Revolinsky, Bliokh, Swenson) | not yet extracted | Brown 1981 and Andreev 2010 are next for thermal/cathode limits |

Next steps, in order: (1) visually re-check equations 15.1–15.56; (2) visually review the 36 unreviewed figure crops and write curve descriptions; (3) transcribe Tables 15.1–15.3; (4) follow the cross-chapter references listed at the end of the equations file (4.37, 5.70, 8.12/8.25/8.59/8.67/8.68/8.72) one at a time. Nothing here is marked `approved`; that needs human sign-off.
