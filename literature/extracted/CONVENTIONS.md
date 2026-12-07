# Extraction conventions for this repo

Concrete application of [extraction_method.md](extraction_method.md) to the textbooks. Read that file first; this one only
fixes the file layout, IDs, templates and status rules so that several people (or agents) can extract in parallel
without colliding.

## Sources and page numbers

| Key | Book | Printed ↔ PDF page offset |
|---|---|---|
| `carter` | R. G. Carter, *Microwave and RF Vacuum Electronic Power Sources*, Cambridge UP (2018) | printed = PDF − 35 (check per page; running heads show the printed number) |
| `hpm` | Benford, Swegle, Schamiloglu, *High Power Microwaves*, 3rd ed., CRC Press (2016) | printed = PDF − 3 in Ch. 7 (check per page) |

Always record **both** numbers. The PDF TOC bookmarks and `tools/pdfcrop.py` use **PDF page** numbers (1-based).
Text in this repo is paraphrased; only short equation transcriptions and figure/table crops (evidence) reproduce the source.

## Three locations (all keyed by the same IDs)

| Role (extraction_method §3) | Where | Rule |
|---|---|---|
| **Evidence archive** | `literature/extracted/evidence/` (`raw_text/`, `pages/`, `crops/`) and `literature/extracted/manifest.csv` | Raw/unreviewed. Never edit a crop by hand; regenerate it. |
| **Approved knowledge** | `literature/extracted/knowledge/` (`topics/`, `equations/`, `figures/`, `tables/`, `worked_examples/`) | Reviewed notes only. No expected answers or test questions. |
| **Benchmark repository** | `literature/benchmarks/` (`reference_data/`, `worked_examples/`, `tests/`) | CSVs, expected values, tolerances, pytest files. Implementations live in `analytical_models/magnetron_theory/`. |

Parallel extraction: each *unit* (a page range, e.g. `carter_ch15b`) writes **only** files whose names start with its
unit key, and its own manifest fragment `manifest/<unit>.csv`. `python tools/merge_manifest.py` merges fragments into
`manifest.csv`, validates IDs, status values and file paths, and reports dangling `related_ids`.

## IDs (stable, predictable, book-qualified; use the book's own numbering)

| Item | Pattern | Example |
|---|---|---|
| Section / derivation | `sec-<book>-<section>` | `sec-carter-15.2.3` |
| Equation | `eq-<book>-<number as printed>` | `eq-carter-15.22`, `eq-hpm-7.14` |
| Figure | `fig-<book>-<number>` | `fig-carter-15.8` |
| Table | `tbl-<book>-<number>` | `tbl-hpm-7.1` |
| Worked example / case study | `ex-<book>-<section or number>` | `ex-carter-15.7.3` |
| Unnumbered equation | `eq-<book>-<section>-u<n>` (n = order on the page) | `eq-carter-15.6.5-u1` |
| Exclusion (deliberately skipped) | `skip-<book>-<section>` | `skip-carter-15.3.3` |

Because IDs are predictable you may reference an ID owned by another unit in `related_ids` before it exists;
the merge tool tells you later whether it resolved.

## Manifest fragment (`manifest/<unit>.csv`)

Header (exactly): `id,type,book,chapter,section,title,printed_page,pdf_page,priority,tags,related_ids,status,evidence,knowledge,benchmark,notes`

* `type`: `section|equation|figure|table|example|exclusion`
* `priority`: `Core` (needed to build/understand the baseline geometry or power-limit model), `Prerequisite`,
  `Reference`, `Out of scope`. One row per section even when only a heading is captured. Record deliberate exclusions
  as `type=exclusion` with the reason in `notes` so they are distinguishable from misses.
* `tags` and `related_ids`: `;`-separated. Tags come from the controlled list below (add new ones sparingly and say so
  in your report). Link generously: every equation → its section, definitions' source, figure(s), the equations it uses
  or feeds, and its worked example.
* `status`: `extracted` → `verified` → `approved`.
  * `extracted`: asset captured, not yet independently checked.
  * `verified`: LaTeX re-read against the crop symbol by symbol (signs, roots, sub/superscripts, Greek), dimensions
    checked, physical meaning/validity recorded, and (if implemented) code checked against an independent reference.
  * `approved`: **human sign-off only.** Agents must never set it.
* `evidence`, `knowledge`, `benchmark`: repo-relative paths (`;`-separated if several) — to the crop PNG, to the
  knowledge file (+ `#anchor` = the ID), to the CSV/JSON/test. Empty only if truly not applicable.

Controlled tags: `hull`, `hartree`, `cutoff`, `brillouin`, `hub`, `spoke`, `guiding-centre`, `crossed-field`,
`planar`, `cylindrical`, `dispersion`, `space-harmonics`, `pi-mode`, `mode-separation`, `strapping`, `rising-sun`,
`coaxial`, `vane`, `hole-and-slot`, `resonator`, `q-factor`, `loading`, `coupling`, `threshold`, `operating-region`,
`efficiency`, `power-limit`, `thermal`, `cooling`, `cathode`, `back-bombardment`, `secondary-emission`, `magnet`,
`scaling`, `dimensionless`, `design-procedure`, `pushing`, `pulling`, `rieke`, `performance-chart`, `spectrum`,
`mode-competition`, `boundary-conditions`, `worked-example`, `relativistic`, `cw`, `pulsed`, `high-average-power`,
`frequency-limit`, `breakdown`, `multipactor`, `pic`, `boundary-assumption`.

## Knowledge file templates

### Topic note — `knowledge/topics/<unit>_<slug>.md`

```
# <Title>
Sources: <sec IDs with printed (PDF) pages>      Priority: Core|…      Status: extracted|verified
## Role in the 5.8 GHz / 10–100 kW CW design model     (what this contributes to geometry or the power-limit estimate)
## Starting assumptions
## Derivation outline        (numbered steps in your own words; cite equation IDs)
## Results                   (the equations that matter, with LaTeX; ID + printed page for each)
## Applicability and limits  (what is held fixed, validity range, where it breaks; flag anything specific to
                              pulsed/relativistic vs CW, or to 5.8 GHz scaling)
## Numbers worth remembering (typical values the text gives, with the ID of where they appear)
## Linked assets             (equations / figures / tables / examples, by ID)
## Open questions, ambiguities, suspected errata in the source
```
Distinguish **source facts** from **your inference** (prefix inferences with “Inference:”).

### Equation record — `knowledge/equations/<unit>.md`, one `###` block per equation

```
### eq-carter-15.22 — Characteristic voltage (Hartree threshold at the π-mode)
- **Source:** Carter §15.2.3, eq. (15.22), printed p. 574 (PDF 609)
- **Crop:** ../../evidence/crops/eq-carter-15.22.png
- **LaTeX (source form):**
  $$V_0 = \frac{m_0}{2e}\,r_a^2\,\omega_s^2$$
- **Symbols / units:** `V_0` anode voltage [V]; `m_0` electron rest mass [kg]; `e` electron charge magnitude [C]; …
- **Conventions:** sign/direction conventions, which solution branch, which mode/harmonic, SI vs Gaussian, e positive?
- **Held fixed / varied:** …
- **Validity:** non-relativistic? planar vs cylindrical? hub model? quasi-static? …
- **Derived forms:** (clearly labelled *derived*, never replacing the source form)
- **Related:** eq-…, fig-…, sec-…, ex-…
- **Implementation:** `analytical_models/magnetron_theory/<unit>.py::func_name` (SI in/out) or `none`
- **Check:** how it was independently checked (worked example, limiting case, dimensional analysis, cross-equation consistency)
- **Status:** extracted | verified
```

### Figure record — `knowledge/figures/<unit>.md`

Per figure: ID, caption (short paraphrase), source pages, crop path, **what each panel/curve shows**, axes (quantity,
unit, linear/log, range), fixed parameters, what is swept, what the reader should conclude, equations it illustrates,
and a **Data** line: `none needed` | `vector-extracted` | `digitised from figure` | `table in source` | `deferred (why)`.

### Table record — `knowledge/tables/<unit>.md` + CSV in `benchmarks/reference_data/`

Crop, headings, units, footnotes, and a CSV with row/column alignment checked.

### Worked example — `knowledge/worked_examples/<unit>.md` (procedure only; **answers go to benchmarks**)

Source and page, inputs with units, the procedure as a list of equation IDs in the order used, which intermediate
quantities the source states, assumptions. Expected values, rounding and tolerance go to
`benchmarks/worked_examples/<id>.json`:
`{"id", "source", "inputs": {name: {"value", "unit"}}, "expected": {name: {"value", "unit", "source_precision"}}, "rtol", "equations": [ids], "notes"}`.

## Figures: crops and data

* Crop from the rendered page, never from embedded-image extraction alone: `python tools/pdfcrop.py fig <book> <pdf_page> "Figure 15.8" --id fig-carter-15.8`
  (auto-crop is a heuristic: **open the PNG** and check all panels, axes, tick labels, legend and caption are present;
  otherwise use `pdfcrop.py clip` with an explicit rectangle). Equations: `pdfcrop.py eq … "(15.22)" --id eq-carter-15.22`.
* Quantitative curves that the design model needs (dispersion curves, performance charts, Q/frequency/efficiency
  curves, limit charts …) get data. First try **vector extraction** — if `page.get_drawings()` contains the curve as
  paths, the points are exact to PDF precision (record the method as `vector-extracted`; calibrate axes from tick marks).
  Otherwise raster-digitise: calibrate both axes from ≥2 ticks each, confirm linear vs log, record curve/panel IDs.
* Save as `benchmarks/reference_data/<fig-id>__<curve-id>.csv` (columns with units in the header) plus
  `<fig-id>__<curve-id>.meta.json`: `{"figure_id","curve_id","panel","method":"vector-extracted|digitised from figure|computed|table",
  "x":{"quantity","unit","scale"},"y":{…},"calibration":{…},"fixed_parameters":{…},"estimated_uncertainty":{"x","y"},"derived_from_equation":null|id}`.
* `computed` curves (regenerated from an equation) are stored separately and are **not** independent benchmarks of
  that same equation.
* Do not digitise decorative or purely illustrative figures; say `none needed`.

## Code and tests

* Implementations: `analytical_models/magnetron_theory/<unit>.py` (module name = unit key). Pure functions, SI units
  in and out, type-hinted, docstring cites equation IDs and states validity. No notebook state, no plotting. Use
  `numpy`/`scipy` only. Do **not** modify the existing notebooks in `analytical_models/`.
* Tests: `literature/benchmarks/tests/test_<unit>.py` (pytest). Compare against *independent* references: worked
  examples with values quoted in the source, tabulated/digitised data, limiting cases with closed forms, or
  consistency between two different equations in the source. State which in each test’s docstring. Never test a
  function against data generated by itself.
* Run with `~/microwave_env/bin/python -m pytest literature/benchmarks -q` from the repo root (tests add the repo root to `sys.path`
  via `conftest.py`).

## Rules of thumb for “approved-quality” notes

An asset may be marked `verified` only if someone can go from the note back to the exact page and reproduce the
interpretation without guessing a unit, convention, branch or parameter. If the source is ambiguous or you suspect a
misprint, say so under *Open questions* and keep the source form unchanged.
