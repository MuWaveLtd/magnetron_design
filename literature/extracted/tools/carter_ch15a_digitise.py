"""Raster digitisation of the quantitative figures of Carter Ch.15 (unit carter_ch15a).

Regenerates benchmarks/reference_data/fig-carter-15.{5,7,9,11,12}__*.csv and *.meta.json from the PDF.
Method: the figures are embedded greyscale rasters (no vector paths). Axes are calibrated from the detected
gridline pixel positions (listed in CAL below); curve centres are the mean row of the dark pixel runs in
selected pixel columns. Columns that contain markers, legends or merged curves are skipped.

  python tools/carter_ch15a_digitise.py
"""
import csv, json, pathlib
import numpy as np
import pymupdf
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "benchmarks" / "reference_data"
PDF = next((ROOT / "pdfs").glob("Microwave and RF Vacuum*.pdf"))
DOC = pymupdf.open(PDF)


def raster(pdf_page, idx=0):
    pg = DOC[pdf_page - 1]
    pix = pymupdf.Pixmap(DOC, pg.get_images(full=True)[idx][0])
    if pix.n != 3 or pix.alpha:
        pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
    return np.array(Image.frombytes("RGB", (pix.width, pix.height), pix.samples).convert("L")) < 110


def runs(col):
    ys = np.where(col)[0]
    if len(ys) == 0:
        return []
    out, s, p = [], ys[0], ys[0]
    for y in ys[1:]:
        if y != p + 1:
            out.append((s, p)); s = y
        p = y
    out.append((s, p))
    return [((s + e) / 2.0, e - s + 1) for s, e in out]


def columns(a, px, grid_rows, ymask):
    col = a[:, int(round(px))].copy()
    for g in grid_rows:
        col[int(g) - 3:int(g) + 4] = False
    col[:ymask[0]] = False
    col[ymask[1]:] = False
    return runs(col)


def write(fig, curve, header, rows, meta):
    OUT.mkdir(parents=True, exist_ok=True)
    stem = OUT / f"{fig}__{curve}"
    with open(f"{stem}.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    meta = {"figure_id": fig, "curve_id": curve, **meta}
    (OUT / f"{fig}__{curve}.meta.json").write_text(json.dumps(meta, indent=2) + "\n")
    print(stem.name, len(rows), "points")


def lin(p0, v0, p1, v1):
    return lambda p: v0 + (p - p0) * (v1 - v0) / (p1 - p0)


def fig_15_12():
    a = raster(616)
    xv = lin(119, 1.0, 1111, 5.0)
    yv = lin(776.5, 0.0, 11.5, 1.0)
    rows = []
    for x in range(250, 1105, 12):
        if any(abs(x - g) <= 4 for g in (119, 365.5, 613, 860.5, 1111)):
            continue
        r = columns(a, x, [11.5, 165.5, 319.5, 470.5, 626.5, 776.5], (8, 780))
        if len(r) == 1:
            rows.append((round(xv(x), 4), round(yv(r[0][0]), 4)))
    write("fig-carter-15.12", "efficiency", ["Bz_over_B0", "eta_e"], rows, {
        "panel": "single", "method": "digitised from figure",
        "x": {"quantity": "Bz/B0", "unit": "1", "scale": "linear"},
        "y": {"quantity": "electronic efficiency", "unit": "1", "scale": "linear"},
        "calibration": {"x": "gridlines x=1..5 at pixel columns 119,365.5,613,860.5,1111",
                        "y": "gridlines y=0..1 at pixel rows 776.5,626.5,470.5,319.5,165.5,11.5",
                        "image": "PDF p616 (printed 581) embedded raster 1133x891"},
        "fixed_parameters": {}, "estimated_uncertainty": {"x": 0.01, "y": 0.006},
        "derived_from_equation": None,
        "notes": "Curve is itself plotted from eq. 15.49 in the book; the digitised points are an independent check of the transcribed equation."})


def fig_15_9():
    a = raster(612)
    xp = lambda b: 99.5 + b * (1112.5 - 99.5) / 4.0
    yv = lin(832, 0.0, 558.5, 5.0)
    grid = [11.5, 38, 289, 558.5, 832]
    cur = {k: [] for k in ("hull", "n3", "n4", "n5")}
    for b in np.arange(1.60, 3.91, 0.05):
        r = columns(a, xp(b), grid, (14, 828))
        r = [(c, t) for c, t in r if 2 <= t <= 7]  # thickness 1 = gridline remnant
        if len(r) != 4 or any(abs(yv(c) - 10.0) < 0.2 for c, _ in r):
            continue
        for k, (c, _) in zip(("hull", "n3", "n4", "n5"), r):  # top-to-bottom ordering
            cur[k].append((round(b, 3), round(yv(c), 4)))
    labels = {"hull": "Hull cut-off curve", "n3": "threshold n=3", "n4": "threshold n=4 (pi mode)", "n5": "threshold n=5"}
    for k, rows in cur.items():
        write("fig-carter-15.9", k, ["Bz_over_B0", "Va_over_V0"], rows, {
            "panel": "single", "method": "digitised from figure",
            "x": {"quantity": "Bz/B0 (characteristic field of the n=4 mode)", "unit": "1", "scale": "linear"},
            "y": {"quantity": "Va/V0 (characteristic voltage of the n=4 mode)", "unit": "1", "scale": "linear"},
            "calibration": {"x": "gridlines x=1,2,3,4 at pixel columns 352,604,856.5,1112.5 (x=0 at 99.5)",
                            "y": "gridlines 0,5,10,15 at pixel rows 832,558.5,289,11.5",
                            "image": "PDF p612 (printed 577) embedded raster 1133x928"},
            "fixed_parameters": {"curve": labels[k], "Nv": 8, "assumption": "all modes at the same frequency omega (inferred from the plotted tangent points)"},
            "estimated_uncertainty": {"x": 0.01, "y": 0.04}, "derived_from_equation": None,
            "notes": "Curves identified by vertical ordering (hull > n=3 > n=4 > n=5); columns with markers, legend or merged curves skipped."})


def fig_15_7():
    a = raster(608)
    xp = lambda r: 162 + (r - 1.0) * (1110 - 162)
    yv = lin(880, 0.0, 186, 0.8)
    grid = [8.5, 186, 360, 533.5, 706.5, 880]
    cur = {3: [], 4: [], 5: []}
    for r_rc in np.arange(1.05, 1.96, 0.1):
        r = columns(a, xp(r_rc), grid, (12, 876))
        r = [(c, t) for c, t in r if yv(c) < 0.7 or r_rc > 1.5]  # drop the legend box
        r = [(c, t) for c, t in r if yv(c) > 0.01]
        if len(r) != 3:
            continue
        for n, (c, _) in zip((3, 4, 5), r):
            cur[n].append((round(r_rc, 3), round(yv(c), 4)))
    for n, rows in cur.items():
        write("fig-carter-15.7", f"n{n}", ["r_over_rc", "Etheta_over_Etheta_ra"], rows, {
            "panel": "single", "method": "digitised from figure",
            "x": {"quantity": "r/rc", "unit": "1", "scale": "linear"},
            "y": {"quantity": "E_theta(r)/E_theta(ra)", "unit": "1", "scale": "linear"},
            "calibration": {"x": "gridlines r/rc=1,1.2,...,2 at pixel columns 162..1110",
                            "y": "gridlines 0..0.8 at pixel rows 880,706.5,533.5,360,186",
                            "image": "PDF p608 (printed 573) embedded raster 1131x983"},
            "fixed_parameters": {"Ra": 2, "n": n}, "estimated_uncertainty": {"x": 0.01, "y": 0.01},
            "derived_from_equation": None,
            "notes": "Sampled midway between the marker symbols (markers sit at r/rc = 1.1,1.2,...)."})


def fig_15_5():
    a = raster(606)
    xv = lambda px: (px - 147.5) / ((1484.5 - 147.5) / 6.0)
    yv = lambda py: (252.0 - py) / 245.0
    rows = []
    for xc in (2.0, 4.0):
        for dx in (-0.1, -0.05, 0.05, 0.1):
            px = int(round(147.5 + (xc + dx) * (1484.5 - 147.5) / 6.0))
            r = runs(a[8:126, px])
            if r:
                rows.append((round(xc + dx, 3), round(yv(r[0][0] + 8), 4)))
    write("fig-carter-15.5", "sinusoid_peak", ["x_over_p", "V_over_Vg"], rows, {
        "panel": "single", "method": "digitised from figure",
        "x": {"quantity": "x/p", "unit": "1", "scale": "linear"},
        "y": {"quantity": "V/Vg", "unit": "1", "scale": "linear"},
        "calibration": {"x": "gridlines x/p=0,2,4,6 at pixel columns 147.5,591.5,1038.5,1484.5",
                        "y": "gridlines V/Vg=+-1,+-0.5,0 at pixel rows 5.5,129.5,252,375.5,498",
                        "image": "PDF p606 (printed 571) embedded raster 1508x618"},
        "fixed_parameters": {"p_over_w": 2, "note": "w/p = 0.5 deduced from the flat-top width 0.53 of the piecewise wave"},
        "estimated_uncertainty": {"x": 0.01, "y": 0.01}, "derived_from_equation": None,
        "notes": "Only the part of the thin sinusoid that rises above the +0.5 flat of the piecewise-linear wave (near its crests at x/p=2,4) is separable from the thick curve."})


def fig_15_11():
    a = raster(614)
    xp = lambda b: 112 + b * (1111.5 - 112) / 4.0
    yv = lin(830.5, 0.0, 13, 15.0)
    rows = []
    for b in (1.5, 2.0, 2.5, 3.0, 3.5):
        c = int(round(xp(b)))
        cnt = a[60:828, c - 13:c + 14].sum(axis=1)
        gr = np.where(cnt >= 21)[0] + 60
        gr = [g for g in gr if abs(g - 285) > 3 and abs(g - 557) > 3 and 300 < g < 828]
        rows.append((b, round(yv(float(np.mean(gr))), 3)))  # centre row of the + marker's horizontal arm
    write("fig-carter-15.11", "threshold_b_markers", ["Bz_over_B0", "Va_over_V0"], rows, {
        "panel": "single", "method": "digitised from figure",
        "x": {"quantity": "Bz/B0", "unit": "1", "scale": "linear"},
        "y": {"quantity": "Va/V0 (threshold from eq. 15.44, curve b)", "unit": "1", "scale": "linear"},
        "calibration": {"x": "gridlines x=0..4 at pixel columns 112,361,609.5,858.5,1111.5",
                        "y": "gridlines 0,5,10,15 at pixel rows 830.5,557,285,13",
                        "image": "PDF p614 (printed 579) embedded raster 1134x932"},
        "fixed_parameters": {"tube": "Litton 4J50 (dimensions not given on the cited pages)"},
        "estimated_uncertainty": {"x": 0.01, "y": 0.03}, "derived_from_equation": None,
        "notes": "The + markers on the dashed curve (b) are at Bz/B0 = 1.5,2,2.5,3,3.5."})


if __name__ == "__main__":
    fig_15_12(); fig_15_9(); fig_15_7(); fig_15_5(); fig_15_11()
