"""Vector extraction of HPM Ch.7 figures 7.10, 7.13, 7.14, 7.15 (unit hpm_ch07a).

Curves in these figures are PDF vector paths, so the points are exact to PDF precision once the axes are
calibrated from the tick marks (tick positions below were read from page.get_drawings()).
Run:  ~/microwave_env/bin/python hpm_ch07a_extract_vectors.py
Writes benchmarks/reference_data/<fig>__<curve>.csv and .meta.json
"""
import csv
import json
import pathlib

import numpy as np
import pymupdf

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "benchmarks" / "reference_data"
PDF = next((ROOT / "pdfs").glob("High Power Microwaves*.pdf"))
doc = pymupdf.open(PDF)


def lin(p0, v0, p1, v1):
    """Linear map from PDF coordinate to data value through two calibration ticks."""
    return lambda p: v0 + (p - p0) * (v1 - v0) / (p1 - p0)


def bez(p0, p1, p2, p3, n=60):
    t = np.linspace(0, 1, n)[:, None]
    pts = [np.array([q.x, q.y]) for q in (p0, p1, p2, p3)]
    return (1 - t) ** 3 * pts[0] + 3 * (1 - t) ** 2 * t * pts[1] + 3 * (1 - t) * t ** 2 * pts[2] + t ** 3 * pts[3]


def write(fig, curve, panel, header, rows, xq, yq, calib, fixed, unc, method="vector-extracted", note=""):
    OUT.mkdir(parents=True, exist_ok=True)
    stem = OUT / f"{fig}__{curve}"
    with open(f"{stem}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow([f"{v:.6g}" for v in r])
    meta = {
        "figure_id": fig, "curve_id": curve, "panel": panel, "method": method,
        "x": xq, "y": yq, "calibration": calib, "fixed_parameters": fixed,
        "estimated_uncertainty": unc, "derived_from_equation": None,
        "notes": "Pixel data of the author's plotted curve; " + note,
    }
    with open(f"{stem}.meta.json", "w") as f:
        json.dump(meta, f, indent=2)
    print(stem.name, len(rows))


def pts_of(items):
    """Polyline vertices from consecutive 'l' items."""
    out = [items[0][1]]
    for it in items:
        out.append(it[2])
    return out


def centre(r):
    return (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2


# ---------------------------------------------------------------- Fig 7.10 (PDF page 244)
pg = doc[243]
dr = pg.get_drawings()
fx = lin(183.84, 0.0, 331.55, 7.0)        # mode number n: frame left edge = 0, right edge = 7
fy = lin(180.111, 0.0, 73.152, 1500.0)    # frequency [MHz]: frame bottom = 0, frame top = 1500
cal = {"x": "frame left edge x=183.84 pt -> n=0, right edge 331.55 pt -> n=7 (page 244)",
       "y": "frame bottom y=180.11 pt -> 0 MHz, top y=73.15 pt -> 1500 MHz"}
fixed = {"r_c_cm": 7.3, "r_a_cm": 9.7, "r_1_cm": 12.5, "r_2_cm": 16.2, "cavities": 14, "angular_width_deg": 10.3}
lower_up = dr[26]["items"]
lower = pts_of(lower_up[:7])
upper = pts_of(lower_up[7:])
rows_l = sorted((fx(p.x), fy(p.y)) for p in lower)
rows_u = sorted((fx(p.x), fy(p.y)) for p in upper)
hdr = ["n", "f_MHz"]
unc = {"x": "0 (integer mode numbers)", "y": "~2 MHz (line width 0.75 pt = 10 MHz; vertex positions exact)"}
xq = {"quantity": "azimuthal mode number n", "unit": "1", "scale": "linear"}
yq = {"quantity": "frequency", "unit": "MHz", "scale": "linear"}
write("fig-hpm-7.10", "rising_sun_lower", "single", hdr, rows_l, xq, yq, cal, fixed, unc)
write("fig-hpm-7.10", "rising_sun_upper", "single", hdr, rows_u, xq, yq, cal, fixed, unc)
uni = pts_of(dr[28]["items"])
rows_c = sorted((fx(p.x), fy(p.y)) for p in uni)
write("fig-hpm-7.10", "uniform_14cavity", "single", hdr, rows_c, xq, yq, cal,
      dict(fixed, r_d_cm=14.35, note="uniform cavities of depth (r1+r2)/2"), unc,
      note="dashed curve with + markers; vertices coincide with the markers")

# ---------------------------------------------------------------- Fig 7.13 and 7.14 (PDF page 249)
pg = doc[248]
dr = pg.get_drawings()
# Fig 7.13 axes: B 0..12 kG at x=279.64..448.71 (ticks every 2 kG); I 0..40 kA at y=216.66..73.15; V 0..400 kV same pixels
bx = lin(279.64, 0.0, 448.71, 12.0)
iy = lin(216.66, 0.0, 73.15, 40.0)
vy = lin(216.66, 0.0, 73.15, 400.0)
cal13 = {"x": "x=279.64 pt -> 0 kG, 448.71 pt -> 12 kG", "y_left": "y=216.66 pt -> 0 kA, 73.15 pt -> 40 kA",
         "y_right": "y=216.66 pt -> 0 kV, 73.15 pt -> 400 kV"}
fixed13 = {"device": "MIT A6", "N": 6, "r_c_cm": 1.58, "r_a_cm": 2.11}
unc13 = {"x": "~0.02 kG", "y": "~0.1 kA / ~1 kV (marker size 2 pt = 0.56 kA)"}
xq = {"quantity": "axial magnetic field Bz", "unit": "kG", "scale": "linear"}
vline = dr[19]["items"][0]
write("fig-hpm-7.13", "V_fit_line", "single", ["Bz_kG", "V_kV"],
      [(bx(vline[1].x), vy(vline[1].y)), (bx(vline[2].x), vy(vline[2].y))], xq,
      {"quantity": "voltage", "unit": "kV", "scale": "linear"}, cal13, fixed13, unc13,
      note="straight line drawn through the voltage data")
cur = dr[19]["items"][1]
pts = bez(cur[1], cur[2], cur[3], cur[4], 40)
write("fig-hpm-7.13", "I_fit_curve", "single", ["Bz_kG", "I_kA"], [(bx(x), iy(y)) for x, y in pts], xq,
      {"quantity": "current", "unit": "kA", "scale": "linear"}, cal13, fixed13, unc13,
      note="smooth curve through the current data (single cubic Bezier sampled at 40 points)")
vpts, ipts = [], []
for x in dr:
    if len(x["items"]) == 4 and x["rect"].width < 6 and x["rect"].y1 < 400:
        cx, cy = centre(x["rect"])
        if x["fill"] == (0.0, 0.0, 0.0):
            vpts.append((bx(cx), vy(cy)))
        else:
            ipts.append((bx(cx), iy(cy)))
write("fig-hpm-7.13", "V_data", "single", ["Bz_kG", "V_kV"], sorted(vpts), xq,
      {"quantity": "voltage", "unit": "kV", "scale": "linear"}, cal13, fixed13, unc13,
      note="filled markers (right axis)")
write("fig-hpm-7.13", "I_data", "single", ["Bz_kG", "I_kA"], sorted(ipts), xq,
      {"quantity": "current", "unit": "kA", "scale": "linear"}, cal13, fixed13, unc13,
      note="open circles (left axis)")

# Fig 7.14: x ticks every 1 kG, 295.47 pt -> 2 kG ... 463.71 pt -> 12 kG; y 0..8 relative units at 672.66..533.98 pt
bx = lin(295.47, 2.0, 463.71, 12.0)
py = lin(672.657, 0.0, 533.983, 8.0)
cal14 = {"x": "x=295.47 pt -> 2 kG, 463.71 pt -> 12 kG", "y": "y=672.66 pt -> 0, 533.98 pt -> 8 (relative power units)"}
fixed14 = {"device": "MIT A6", "note": "relative units; peak ~0.9 GW at Bz~0.76 T per text p. 246"}
unc14 = {"x": "~0.02 kG", "y": "~0.1 (relative units)"}
xq = {"quantity": "axial magnetic field Bz", "unit": "kG", "scale": "linear"}
yq = {"quantity": "microwave power", "unit": "relative units", "scale": "linear"}
pts = []
for it in dr[38]["items"]:
    pts.extend(bez(it[1], it[2], it[3], it[4], 20))
write("fig-hpm-7.14", "P_curve", "single", ["Bz_kG", "P_rel"], [(bx(x), py(y)) for x, y in pts], xq, yq, cal14, fixed14,
      unc14, note="smooth curve drawn through the data (7 cubic Bezier segments sampled)")
ppts = []
for x in dr:
    if len(x["items"]) == 4 and x["rect"].width < 6 and x["rect"].y0 > 500:
        cx, cy = centre(x["rect"])
        ppts.append((bx(cx), py(cy)))
write("fig-hpm-7.14", "P_data", "single", ["Bz_kG", "P_rel"], sorted(ppts), xq, yq, cal14, fixed14, unc14,
      note="filled markers")

# ---------------------------------------------------------------- Fig 7.15 (PDF page 250)
pg = doc[249]
dr = pg.get_drawings()
bx = lin(162.0, 0.0, 332.8, 10.0)
vy = lin(231.107, 0.0, 89.8, 800.0)
cal15 = {"x": "x=162.0 pt -> 0 kG, 332.8 pt -> 10 kG", "y": "y=231.11 pt -> 0 kV, 89.8 pt -> 800 kV"}
fixed15 = {"device": "MIT A6", "mode": "2pi (n=6)", "f_GHz": 4.55, "r_c_cm": 1.58, "r_a_cm": 2.11}
unc15 = {"x": "~0.03 kG", "y": "~1 kV"}
xq = {"quantity": "axial magnetic field Bz", "unit": "kG", "scale": "linear"}
yq = {"quantity": "voltage", "unit": "kV", "scale": "linear"}
hull = dr[4]["items"][0]
pts = bez(hull[1], hull[2], hull[3], hull[4], 80)
write("fig-hpm-7.15", "hull_cutoff", "single", ["Bz_kG", "V_kV"], sorted((bx(x), vy(y)) for x, y in pts), xq, yq, cal15,
      fixed15, unc15, note="Hull curve drawn as a single cubic Bezier from (0,0) to ~(9.85 kG, 885 kV); sampled at 80 points")
bh = dr[4]["items"][2]
write("fig-hpm-7.15", "buneman_hartree", "single", ["Bz_kG", "V_kV"],
      [(bx(bh[1].x), vy(bh[1].y)), (bx(bh[2].x), vy(bh[2].y))], xq, yq, cal15, fixed15, unc15,
      note="straight line segment drawn in the figure; endpoints only")
pk = dr[5]["items"][0]
write("fig-hpm-7.15", "max_power_voltage", "single", ["Bz_kG", "V_kV"],
      [(bx(pk[1].x), vy(pk[1].y)), (bx(pk[2].x), vy(pk[2].y))], xq, yq, cal15, fixed15, unc15,
      note="dashed line: voltage of maximum power at a given Bz between 4 and 10 kG; endpoints only")
for x in dr:
    if len(x["items"]) == 4 and x["rect"].width < 4 and 150 < x["rect"].y0 < 180:
        cx, cy = centre(x["rect"])
        write("fig-hpm-7.15", "peak_power_point", "single", ["Bz_kG", "V_kV"], [(bx(cx), vy(cy))], xq, yq, cal15,
              fixed15, unc15, note="solid dot = peak-power operating point")
