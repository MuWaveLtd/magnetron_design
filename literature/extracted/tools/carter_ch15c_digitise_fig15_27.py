"""Raster digitisation of Carter Fig. 15.27 (4J50 performance chart) -> benchmarks/reference_data/.

Usage (from repo root):  python literature/extracted/tools/carter_ch15c_digitise_fig15_27.py [--overlay]

Method: the figure is an embedded 1497x1050 grey-scale scan.  Axes are calibrated from the vertical grid lines
(0,4,8,24,28,32 A) and horizontal grid lines (24,20,16,12,8 kV) detected in the image (least-squares line fit).
Solid curves (Gauss lines, power contours) are followed column by column from a hand-picked start pixel with
a local-slope predictor; dashed efficiency contours are followed the same way but may skip gaps.  Start pixels
and per-curve settings are the hand-picked 'SEEDS' below (read off the zoomed image).
"""
import argparse, json, pathlib, sys
import numpy as np
import pymupdf
from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parents[3]
RAW = ROOT / "literature/extracted/evidence/digitise/carter_ch15c_fig15_27_raw.png"
OUT = ROOT / "literature/benchmarks/reference_data"
FIG = "fig-carter-15.27"

# calibration pixels (found from grid lines in the image)
XPX = np.array([101, 270.5, 445, 1132.5, 1302, 1471.0]); XVAL = np.array([0, 4, 8, 24, 28, 32.0])
YPX = np.array([19.5, 257.5, 487, 719.5, 956.0]); YVAL = np.array([24, 20, 16, 12, 8.0])
ax_, bx_ = np.polyfit(XPX, XVAL, 1)
ay_, by_ = np.polyfit(YPX, YVAL, 1)


def px2I(x): return ax_ * np.asarray(x, float) + bx_
def px2V(y): return ay_ * np.asarray(y, float) + by_


def runs(col, thr=1):
    idx = np.flatnonzero(col)
    if idx.size == 0:
        return []
    splits = np.flatnonzero(np.diff(idx) > 1)
    starts = np.r_[idx[0], idx[splits + 1]]
    ends = np.r_[idx[splits], idx[-1]]
    return list(zip(starts, ends))


def track(dark, x0, y0, theta_deg, tol=6, maxthick=10, nfit=30, max_gap=30, snap=10, max_dev=2.5, turn=0.3, max_steps=3000,
          bounds=(103, 1470, 22, 953)):
    """Arc-length curve follower.  Start at (x0,y0) (snapped to the nearest dark pixel), heading theta_deg
    (image coordinates, y down).  At each 1-px step the centre of the dark run on the perpendicular within
    +-tol of the predicted position is taken; thick/missing runs (crossings, dash gaps) are bridged by
    extrapolation for up to max_gap steps."""
    H, W = dark.shape
    ys_, xs_ = np.nonzero(dark[int(y0) - snap:int(y0) + snap + 1, int(x0) - snap:int(x0) + snap + 1])
    if xs_.size:
        k = np.argmin((xs_ - snap) ** 2 + (ys_ - snap) ** 2)
        x0 = x0 - snap + xs_[k]; y0 = y0 - snap + ys_[k]
    th = np.deg2rad(theta_deg)
    pts = [(float(x0), float(y0))]
    miss = 0
    for _ in range(max_steps):
        px, py = pts[-1]
        d = np.array([np.cos(th), np.sin(th)]); n = np.array([-d[1], d[0]])
        nx, ny = px + d[0], py + d[1]
        if not (bounds[0] <= nx <= bounds[1] and bounds[2] <= ny <= bounds[3]):
            break
        offs = np.arange(-tol, tol + 1)
        xi = np.rint(nx + offs * n[0]).astype(int); yi = np.rint(ny + offs * n[1]).astype(int)
        ok = (xi >= 0) & (xi < W) & (yi >= 0) & (yi < H)
        line = np.zeros(offs.size, bool); line[ok] = dark[yi[ok], xi[ok]]
        rs = runs(line)
        found = None
        if rs:
            s, e = min(rs, key=lambda r: abs((r[0] + r[1]) / 2 - tol))
            if e - s + 1 <= maxthick and abs((s + e) / 2 - tol) <= max_dev:
                c = (s + e) / 2 - tol
                found = (nx + c * n[0], ny + c * n[1])
        if found is None:
            miss += 1
            if miss > max_gap:
                break
            pts.append((nx, ny)); pts[-1] = (nx, ny)
        else:
            miss = 0
            pts.append(found)
        if len(pts) >= 8:
            r = np.array(pts[-nfit:])
            if miss == 0:
                v = r[-1] - r[0]
                if np.hypot(*v) > 4:
                    new = np.arctan2(v[1], v[0])
                    th = th + turn * np.arctan2(np.sin(new - th), np.cos(new - th))
    return pts if miss == 0 else pts[:len(pts) - miss]


def track_col(dark, x0, y0, x1, tol=2, maxthick=8, nfit=120, deg=2):
    """Column-wise follower for slowly varying curves (Gauss lines): the position at each column is predicted
    by a polynomial fit of the last nfit points; the dark run centre within +-tol of it is taken, otherwise
    (crossings) the prediction is kept."""
    pts = [(x0, float(y0))]
    for x in range(x0 + 1, x1 + 1):
        r = np.array(pts[-nfit:])
        d = min(deg, 1 if len(r) < 40 else deg)
        with np.errstate(all='ignore'), __import__('warnings').catch_warnings():
            __import__('warnings').simplefilter('ignore')
            c = np.polyfit(r[:, 0], r[:, 1], d)
        pred = np.polyval(c, x)
        pred = min(max(pred, pts[-1][1] - 1.0), pts[-1][1] + 1.0)  # gentle slopes only
        lo, hi = max(int(pred - tol), 0), int(pred + tol) + 1
        col = np.zeros(dark.shape[0], bool); col[lo:hi] = dark[lo:hi, x]
        rs = runs(col)
        y = pred
        if rs:
            s, e = min(rs, key=lambda r_: abs((r_[0] + r_[1]) / 2 - pred))
            if e - s + 1 <= maxthick:
                y = (s + e) / 2
        pts.append((x, y))
    return pts


def follow_waypoints(dark, wps, spacing=10.0, tol=5, maxthick=10, steep=False):
    """Waypoint-guided follower: interpolate hand-picked waypoints (pixel coords) piecewise linearly, sample every
    `spacing` px, and snap each sample to the centre of the nearest dark run on the perpendicular (within +-tol).
    Samples with no dark run (dash gaps, label occlusion) are dropped.  Returns (points, fraction_snapped)."""
    w = np.array(wps, float)
    seg = np.hypot(*np.diff(w, axis=0).T)
    cum = np.r_[0, np.cumsum(seg)]
    out = []; total = 0
    H, W = dark.shape
    for sd in np.arange(0, cum[-1] + 1e-9, spacing):
        k = min(np.searchsorted(cum, sd, side="right") - 1, len(seg) - 1)
        t = (sd - cum[k]) / seg[k]
        pt = w[k] + t * (w[k + 1] - w[k])
        d = (w[k + 1] - w[k]) / seg[k]; n = np.array([-d[1], d[0]])
        offs = np.arange(-tol, tol + 1)
        xi = np.rint(pt[0] + offs * n[0]).astype(int); yi = np.rint(pt[1] + offs * n[1]).astype(int)
        ok = (xi >= 0) & (xi < W) & (yi >= 0) & (yi < H)
        line = np.zeros(offs.size, bool); line[ok] = dark[yi[ok], xi[ok]]
        rs = runs(line); total += 1
        if not rs:
            continue
        a_, b_ = min(rs, key=lambda r: abs((r[0] + r[1]) / 2 - tol))
        if b_ - a_ + 1 > maxthick:
            continue
        c = (a_ + b_) / 2 - tol
        out.append((pt[0] + c * n[0], pt[1] + c * n[1]))
    return out, len(out) / total


# (curve id, kind, label, start pixel x, start pixel y, end pixel x, direction, options)
SEEDS = json.loads((pathlib.Path(__file__).with_suffix(".seeds.json")).read_text())


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--overlay", default=None, help="tag for overlay PNG name")
    a = ap.parse_args()
    img = Image.open(RAW).convert("L")
    arr = np.array(img)
    dark = arr < 120
    OUT.mkdir(parents=True, exist_ok=True)
    ov = Image.open(RAW).convert("RGB"); dr = ImageDraw.Draw(ov)
    for s in SEEDS:
        if s.get("mode") == "wp":
            pts, frac = follow_waypoints(dark, s["wp"], spacing=s.get("spacing", 10), tol=s.get("tol", 5))
            print(f"  {s['id']}: snapped fraction {frac:.2f}")
        elif s.get("mode") == "col":
            pts = track_col(dark, s["x0"], s["y0"], s["x1"])
        else:
            pts = track(dark, s["x0"], s["y0"], s["theta"], tol=s.get("tol", 6), maxthick=s.get("maxthick", 10),
                        max_gap=s.get("max_gap", 30), nfit=s.get("nfit", 40),
                        max_dev=s.get("max_dev", 2.5), turn=s.get("turn", 0.3))
        xs = np.array([p[0] for p in pts]); ys = np.array([p[1] for p in pts])
        step = s.get("step", 1 if s.get("mode") == "wp" else 20)
        sel = np.arange(0, len(xs), step)
        if sel[-1] != len(xs) - 1:
            sel = np.r_[sel, len(xs) - 1]
        I = px2I(xs[sel]); V = px2V(ys[sel])
        o = np.argsort(I); I, V = I[o], V[o]
        cid = s["id"]
        (OUT / f"{FIG}__{cid}.csv").write_text(
            "current_A,voltage_kV\n" + "".join(f"{i:.3f},{v:.3f}\n" for i, v in zip(I, V)))
        resid_I = float(np.max(np.abs(px2I(XPX) - XVAL))); resid_V = float(np.max(np.abs(px2V(YPX) - YVAL)))
        meta = {"figure_id": FIG, "curve_id": cid, "panel": "single panel (Peak kilovolts vs Peak amperes)",
                "method": "digitised from figure",
                "x": {"quantity": "peak anode current", "unit": "A", "scale": "linear"},
                "y": {"quantity": "peak anode voltage", "unit": "kV", "scale": "linear"},
                "calibration": {"x_pixels": XPX.tolist(), "x_values_A": XVAL.tolist(), "y_pixels": YPX.tolist(),
                                "y_values_kV": YVAL.tolist(), "source_image": "embedded 1497x1050 grey-scale image on PDF p. 632",
                                "max_fit_residual_A": round(resid_I, 3), "max_fit_residual_kV": round(resid_V, 3)},
                "fixed_parameters": {"tube": "4J50", "frequency_MHz": 9375, "pulling_figure_MHz": 12,
                                     "note": "peak (pulsed) values; axes exchanged relative to the usual I-V plot"},
                "estimated_uncertainty": {"x": "+-0.15 A", "y": "+-0.08 kV (line width ~4-5 px = 0.02 kV, grid fit +-0.07 kV)"},
                "derived_from_equation": None}
        meta.update(s.get("meta", {}))
        (OUT / f"{FIG}__{cid}.meta.json").write_text(json.dumps(meta, indent=1) + "\n")
        for x, y in zip(xs, ys):
            dr.point([x, y], fill=tuple(s.get('color', (255, 0, 0))))
        print(cid, len(pts), f"I={I[0]:.2f}..{I[-1]:.2f} V={V[0]:.2f}..{V[-1]:.2f}")
    if a.overlay:
        ov.save(ROOT / f"literature/extracted/evidence/digitise/carter_ch15c_fig15_27_overlay_{a.overlay}.png")


if __name__ == "__main__":
    main()
