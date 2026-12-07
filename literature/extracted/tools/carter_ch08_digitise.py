"""Raster digitisation of carter_ch08 figures 8.5, 8.6, 8.12, 8.13, 8.14 (embedded 8-bit grey images, ~450 dpi).

Run from literature/extracted/ with ~/microwave_env/bin/python tools/carter_ch08_digitise.py
Writes benchmarks/reference_data/fig-carter-8.<n>__<curve>.csv and .meta.json (method = "digitised from figure").
Calibration: pixel positions of frame/grid/tick lines found by inspecting the image (constants below, pixel centres),
mapped linearly to the printed tick values. Curves: centre of the dark run in each pixel column (grid lines masked).
Markers (8.13, 8.14): centroids of connected blobs surviving a 9x9 erosion (line thickness is ~4 px, marker ~15 px).
"""
import pymupdf, importlib.util, numpy as np, json, pathlib, csv
from scipy import ndimage

here = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("pc", here / "pdfcrop.py")
pc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pc)
doc = pymupdf.open(pc.BOOKS["carter"])
REF = here.parents[1] / "benchmarks" / "reference_data"
REF.mkdir(parents=True, exist_ok=True)


def load(xref):
    pix = pymupdf.Pixmap(doc, xref)
    if pix.n > 1:
        pix = pymupdf.Pixmap(pymupdf.csGRAY, pix)
    return np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w).copy()


def lin(p0, v0, p1, v1):
    s = (v1 - v0) / (p1 - p0)
    return lambda p: v0 + s * (np.asarray(p, dtype=float) - p0)


def write(fig, curve, panel, xq, xu, yq, yu, xs, ys, calib, fixed, unc, note=""):
    base = REF / f"{fig}__{curve}"
    with open(str(base) + ".csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow([f"{xq} [{xu}]", f"{yq} [{yu}]"])
        for x, y in zip(xs, ys):
            w.writerow([f"{x:.5g}", f"{y:.5g}"])
    meta = {"figure_id": fig, "curve_id": curve, "panel": panel, "method": "digitised from figure",
            "x": {"quantity": xq, "unit": xu, "scale": "linear"}, "y": {"quantity": yq, "unit": yu, "scale": "linear"},
            "calibration": calib, "fixed_parameters": fixed, "estimated_uncertainty": unc,
            "derived_from_equation": None, "notes": note}
    json.dump(meta, open(str(base) + ".meta.json", "w"), indent=2)
    print(base.name, len(xs), "points")


def column_trace(dark, cols, rows_excl, row_lo, row_hi, fx, fy):
    xs, ys = [], []
    for c in cols:
        col = np.where(dark[row_lo:row_hi, c])[0] + row_lo
        col = np.array([r for r in col if not any(abs(r - g) < 4 for g in rows_excl)])
        if col.size == 0:
            continue
        xs.append(float(fx(c))); ys.append(float(fy(col.mean())))
    return xs, ys


def blobs(dark):
    core = ndimage.binary_erosion(dark, structure=np.ones((9, 9)))
    lab, n = ndimage.label(core)
    return [ndimage.center_of_mass(lab == i) for i in range(1, n + 1)]


def calib_dict(xpix, xval, ypix, yval, unc_px):
    return {"x_pixels": xpix, "x_values": xval, "y_pixels": ypix, "y_values": yval, "image_pixels_per_pdf_point": 6.2,
            "line_thickness_px": unc_px}


# ---- Figure 8.5: Jy/JC vs B/BH (planar conducting diode) -------------------------------------------------------
a = load(8692); dark = a < 110
fx = lin(161.5, 0, 1119.5, 1); fy = lin(10.5, 1.0, 615.5, 0.2)
cols = [c for c in range(166, 1117, 8) if not any(abs(c - g) < 6 for g in (353, 543.5, 736, 928.5))]
xs, ys = column_trace(dark, cols, [161.5, 312.5, 463.5, 615.5], 16, 757, fx, fy)
write("fig-carter-8.5", "Jy_over_JC", "single", "B_z/B_H", "1", "J_y/J_C", "1", xs, ys,
      calib_dict({"0": 161.5, "1": 1119.5}, {"x0": 0, "x1": 1}, {"1.0": 10.5, "0.2": 615.5}, "grid lines", 4),
      {"geometry": "planar diode", "V_a": "constant"}, {"x": 0.005, "y": 0.005},
      "Curve starts at B/B_H~0.1 in the source; last point is the cut-off end (J/JC=9/(4 pi)=0.716 per text).")

# ---- Figure 8.6: Jy/JC vs Va/Vc ---------------------------------------------------------------------------------
a = load(8693); dark = a < 110
fx = lin(164.5, 0, 1114.5, 5); fy = lin(16, 1.0, 615.5, 0.2)
cols = [c for c in range(354, 1112, 8) if not any(abs(c - g) < 6 for g in (354, 544.5, 735, 924.5))]
xs, ys = column_trace(dark, cols, [165.5, 314.5, 464.5, 615.5], 22, 755, fx, fy)
write("fig-carter-8.6", "Jy_over_JC", "single", "V_a/V_c", "1", "J_y/J_C", "1", xs, ys,
      calib_dict({"0": 164.5, "5": 1114.5}, {"x0": 0, "x1": 5}, {"1.0": 16.0, "0.2": 615.5}, "grid lines", 4),
      {"geometry": "planar diode", "B_z": "constant", "V_c": "Hull cut-off voltage V_H, eq. 8.12"},
      {"x": 0.02, "y": 0.006})


def runs(idx):
    out, s, p = [], None, None
    for i in idx:
        if s is None:
            s = p = i
        elif i == p + 1:
            p = i
        else:
            out.append((s + p) / 2); s = p = i
    if s is not None:
        out.append((s + p) / 2)
    return out


# ---- Figure 8.12: J'+ vs E'c; solid lines of constant Ra and the dashed envelope --------------------------------
a = load(8963); dark = a < 110
fx = lin(127.5, 0.0, 1090.5, 0.3); fy = lin(822, 0.0, 21.5, 1.0)
CAL12 = calib_dict({"E'c=0": 127.5, "E'c=0.3": 1090.5}, {}, {"J'=0": 822.0, "J'=1": 21.5}, "axis tick marks", 4)
starts = runs(np.where(dark[28:815, 1085])[0] + 28)  # one run per solid line at E'c = 0.298, top to bottom
mask = np.zeros_like(dark)
for ra, r0 in zip((2.0, 1.8, 1.6, 1.4, 1.2), starts):
    r, pts = r0, []
    for c in range(1085, 130, -1):  # follow the line leftwards until it merges with the dashed envelope
        ys = np.where(dark[int(r) - 3:int(r) + 4, c])[0] + int(r) - 3
        if ys.size == 0 or ys.max() - ys.min() > 6:
            break
        r = ys.mean(); pts.append((c, r))
    for c, r in pts:
        mask[int(r) - 6:int(r) + 7, c] = True
    pts = pts[::-1]
    sel = pts[::25] + [pts[-1]]
    write("fig-carter-8.12", f"Ra_{ra:.1f}", "single", "E'_c (normalised cathode field)", "1", "J'_+ (normalised cathode current density)", "1",
          [float(fx(c)) for c, _ in sel], [float(fy(r)) for _, r in sel], CAL12,
          {"R_a": ra, "orbit": "first-order Slater", "equation": "8.84"}, {"x": 0.002, "y": 0.005},
          "Solid line from the envelope (left end) to E'_c = 0.3; every 25th pixel column plus the end point.")
rest = dark & ~mask
rest[:28, :] = False; rest[815:, :] = False; rest[:, :135] = False; rest[:, 830:] = False
lab, n = ndimage.label(rest, structure=np.ones((3, 3)))
idx = range(1, n + 1)
pts = [(float(fx(x)), float(fy(y))) for (y, x), s in zip(ndimage.center_of_mass(rest, lab, idx), ndimage.sum(rest, lab, idx))
       if s < 100 and x > 135 + 8 and 0.03 < fy(y) and not (abs(fy(y) - 0.015) < 0.01)]
pts = [p for p in pts if not (p[0] < 0.007 and abs(p[1] * 5 - round(p[1] * 5)) < 0.03 and 0.1 < p[1] < 0.85)]
chain = [min(pts, key=lambda p: p[0] + p[1])]  # lower-left end of the dashed curve
left = [p for p in pts if p != chain[0]]
while left:  # walk along the dashes by nearest neighbour
    nxt = min(left, key=lambda p: (p[0] - chain[-1][0]) ** 2 + (p[1] - chain[-1][1]) ** 2)
    chain.append(nxt); left.remove(nxt)
write("fig-carter-8.12", "envelope", "single", "E'_c (normalised cathode field)", "1", "J'_+ (normalised cathode current density)", "1",
      [p[0] for p in chain], [p[1] for p in chain], CAL12,
      {"orbit": "first-order Slater", "curve": "dashed envelope; points are dash centroids, ordered along the curve"},
      {"x": 0.003, "y": 0.006}, "Lower branch from the origin to the nose (E'_c~0.215), then upper branch back to (0, 0.948).")

# ---- Figure 8.13: J+/JC vs ra/rc (markers) ----------------------------------------------------------------------------
a = load(8986); dark = a < 110
fx = lin(166.5, 1.0, 1113.5, 2.0); fy = lin(762.5, 0.30, 12.5, 0.40)
m = sorted(blobs(dark), key=lambda t: t[1])
write("fig-carter-8.13", "markers", "single", "r_a/r_c", "1", "J_+/J_C", "1",
      [float(fx(x)) for y, x in m], [float(fy(y)) for y, x in m],
      calib_dict({"x=1": 166.5, "x=2": 1113.5}, {}, {"y=0.30": 762.5, "y=0.40": 12.5}, "frame lines", 4),
      {"orbit": "first-order Slater", "condition": "diode just cut off"}, {"x": 0.005, "y": 0.001},
      "Centroids of the diamond markers (r_a/r_c = 1.0, 1.2, ..., 2.0).")

# ---- Figure 8.14: measured Jy/JC vs Va/VH (markers, experimental, r_a/r_c = 2.3 per text) ---------------------------------
a = load(9000); dark = a < 110
fx = lin(140.5, 0.0, 1111.5, 5.0); fy = lin(758.5, 0.0, 11.5, 1.0)
m = sorted(blobs(dark), key=lambda t: t[1])
write("fig-carter-8.14", "experiment_markers", "single", "V_a/V_H", "1", "J_y/J_C", "1",
      [float(fx(x)) for y, x in m], [float(fy(y)) for y, x in m],
      calib_dict({"x=0": 140.5, "x=5": 1111.5}, {}, {"y=0": 758.5, "y=1": 11.5}, "frame/grid lines", 4),
      {"r_a/r_c": 2.3, "source": "measurement quoted from Bradshaw [11]"}, {"x": 0.02, "y": 0.01},
      "Centroids of the diamond markers.")

