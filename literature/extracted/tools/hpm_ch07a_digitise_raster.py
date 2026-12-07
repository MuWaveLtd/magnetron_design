"""Raster digitisation of HPM Ch.7 figures 7.7 and 7.12 (unit hpm_ch07a).

Both plots are embedded greyscale bitmaps (~300 dpi).  Axes are calibrated from tick marks found in the bitmap.
Run:  ~/microwave_env/bin/python hpm_ch07a_digitise_raster.py [--check]   (--check writes overlay PNGs next to the script)
Writes benchmarks/reference_data/<fig>__<curve>.csv and .meta.json  (method = "digitised from figure").
"""
import csv
import json
import pathlib
import sys

import numpy as np
import pymupdf
from scipy import ndimage as ndi

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "benchmarks" / "reference_data"
doc = pymupdf.open(next((ROOT / "pdfs").glob("High Power Microwaves*.pdf")))


def bitmap(xref):
    pix = pymupdf.Pixmap(doc, xref)
    return np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)[:, :, 0]


def write(fig, curve, header, rows, meta):
    OUT.mkdir(parents=True, exist_ok=True)
    stem = OUT / f"{fig}__{curve}"
    with open(f"{stem}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow([f"{v:.5g}" for v in r])
    base = {"figure_id": fig, "curve_id": curve, "panel": "single", "method": "digitised from figure",
            "derived_from_equation": None}
    base.update(meta)
    with open(f"{stem}.meta.json", "w") as f:
        json.dump(base, f, indent=2)
    print(stem.name, len(rows))


# ------------------------------------------------------------------ Fig 7.7: A6 dispersion (PDF p. 241), marker centres
a = bitmap(2361)
# x: tick columns 6 (0) ... 427 (2*pi); y: left-axis tick rows 557.5 (1 GHz) ... 45 (7 GHz); 0 GHz by extrapolation
xt = np.array([6, 76, 149, 219, 290, 363, 427], float)
phase = np.arange(7) / 3.0                   # phase shift per cavity in units of pi: 0, 1/3, ... 2
ytick_rows = np.array([557.5, 473.5, 387.5, 302, 215.5, 129, 45])
ytick_ghz = np.arange(1, 8, dtype=float)
sl, ic = np.polyfit(ytick_rows, ytick_ghz, 1)
row_to_ghz = lambda r: sl * r + ic
# open-circle marker centres (rows) read as the mid-row of each ring/cluster at the tick column (ring edges listed)
upper_rows = [248, 214, 118, 67, 121, 215.5, 248]
lower_rows = [642.5, 529, 461.5, 440, 463, 530, 642.5]
rows_u = [(p, row_to_ghz(r)) for p, r in zip(phase, upper_rows)]
rows_l = [(p, row_to_ghz(r)) for p, r in zip(phase, lower_rows)]
meta = {
    "x": {"quantity": "phase shift per cavity", "unit": "pi rad", "scale": "linear"},
    "y": {"quantity": "frequency", "unit": "GHz", "scale": "linear"},
    "calibration": {"x": "bottom-axis tick columns 6,76,149,219,290,363,427 px -> 0,pi/3,...,2pi (embedded bitmap xref 2361)",
                    "y": "left-axis tick rows 557.5,473.5,387.5,302,215.5,129,45 px -> 1..7 GHz (linear fit); 0 GHz extrapolated"},
    "fixed_parameters": {"device": "MIT A6", "N": 6, "r_c_cm": 1.58, "r_a_cm": 2.11, "psi_deg": 20, "r_d_cm": 4.11},
    "estimated_uncertainty": {"x": "0 (markers sit on the mode phase shifts)", "y": "~0.03 GHz (ring-centre reading, 1 px = 0.012 GHz)"},
    "notes": "Open-circle mode points only (the plotted curve passes through them). Phase column in units of pi.",
}
write("fig-hpm-7.7", "mode_set_0", ["phase_over_pi", "f_GHz"], rows_l, dict(meta, curve_label="lowest-order set (modes 0_0..3_0..)"))
write("fig-hpm-7.7", "mode_set_1", ["phase_over_pi", "f_GHz"], rows_u, dict(meta, curve_label="second-order set (modes 0_1..3_1)"))

# ------------------------------------------------------------------ Fig 7.12: smooth-bore I/I_L vs Bz/B* (PDF p. 248)
a = bitmap(2441)
dark = a < 140
x_of = lambda c: (c - 4.5) / 540.0          # frame left edge = 0, tick at col 544.5 = 1.0 (ticks every 0.1 = 54 px)
y_of = lambda r: (587.0 - r) / 547.5        # row 587 = 0, row 39.5 = 1.0 (ticks every 0.1 = 54.75 px)

solid = []
for c in range(40, 544, 6):
    idx = np.where(dark[12:, c])[0] + 12
    if idx.size:
        run = [idx[0]]
        for r in idx[1:]:
            if r - run[-1] <= 1:
                run.append(r)
            else:
                break
        solid.append((x_of(c), y_of(np.mean(run))))
top_vertical = np.where(dark[20:, 544])[0][0] + 20
solid.append((1.0, y_of(top_vertical + 1)))
solid.insert(0, (0.0, 1.0))
meta = {
    "x": {"quantity": "Bz/B*", "unit": "1", "scale": "linear"},
    "y": {"quantity": "I/I_L (current / Child-Langmuir current at Bz=0)", "unit": "1", "scale": "linear"},
    "calibration": {"x": "tick columns 4.5 -> 0 and 544.5 -> 1.0 (0.1 every 54 px)",
                    "y": "tick rows 587 -> 0 and 39.5 -> 1.0 (0.1 every 54.75 px); embedded bitmap xref 2441"},
    "fixed_parameters": {"geometry": "smooth-bore cylindrical magnetron, several A-K gaps (data)", "source": "Orzechowski and Bekefi 1979"},
}
write("fig-hpm-7.12", "theory_solid", ["Bz_over_Bstar", "I_over_IL"], solid,
      dict(meta, estimated_uncertainty={"x": "~0.005", "y": "~0.01 (line width 4 px = 0.007)"},
           notes="Solid curve = theory ignoring cathode current; last row is the top of the vertical drop at Bz=B*."))

# dashed quadratic fit: isolated elongated components below the solid curve
lab, n = ndi.label(dark[12:585, 20:540])
objs = ndi.find_objects(lab)
dash_pts = []
for i, sl_ in enumerate(objs, start=1):
    h = sl_[0].stop - sl_[0].start
    w = sl_[1].stop - sl_[1].start
    area = (lab[sl_] == i).sum()
    if 10 <= max(h, w) <= 30 and min(h, w) <= 6 and area <= 80:
        cy, cx = ndi.center_of_mass(lab[sl_] == i)
        r = cy + sl_[0].start + 12
        c = cx + sl_[1].start + 20
        dash_pts.append((x_of(c), y_of(r), area, h, w))
frag = sorted((x, y) for x, y, area, h, w in dash_pts if y > 0.1)
write("fig-hpm-7.12", "quadratic_fit_fragments", ["Bz_over_Bstar", "I_over_IL"], frag,
      dict(meta, estimated_uncertainty={"x": "~0.01", "y": "~0.01"},
           notes="Centroids of the isolated dash segments of the dashed quadratic fit that are not hidden by data markers "
                 "(two groups: Bz/B* < 0.4 and > 0.92); the middle of the curve is obscured by markers and not digitised."))
