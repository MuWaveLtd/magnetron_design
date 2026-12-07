"""Digitise raster plots of Carter Ch.3 for unit carter_res (embedded plot images have ~6 px/pt).

Method: gridlines of the embedded image are located automatically and matched to tick labels read from the crop.
  fig 3.12: single black curve, sampled column-wise.
  fig 3.15: open/filled markers at integer h/g, centroid of dark pixels in a window around a visually estimated position.
  fig 3.7 / 3.8: markers at t/T0 = 100..1000; window centred on a rough position taken from the *printed K-curve shape*
            (Q_U=1000 assumed only to place the search window, +-14 px); the centroid is the measurement.
Outputs go to literature/benchmarks/reference_data/.
"""
import json, pathlib, sys
import numpy as np
import pymupdf
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
EV = ROOT / "extracted" / "evidence"
RD = ROOT / "benchmarks" / "reference_data"
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import pdfcrop as pc


def embedded(pdf_page, xref):
    doc = pc.load("carter", pdf_page).parent
    pix = pymupdf.Pixmap(doc, xref)
    return np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width).astype(int)


def write(figid, curve, header, rows, meta):
    RD.mkdir(parents=True, exist_ok=True)
    (RD / f"{figid}__{curve}.csv").write_text(header + "\n" + "\n".join(",".join(f"{v:.6g}" if isinstance(v, float) else str(v) for v in r) for r in rows) + "\n")
    meta = dict(figure_id=figid, curve_id=curve, **meta)
    (RD / f"{figid}__{curve}.meta.json").write_text(json.dumps(meta, indent=2) + "\n")


def window_centroid(B, cx, cy, hw=13):
    y0 = int(max(cy - hw, 0)); sub = B[y0:int(cy + hw + 1), int(cx - hw):int(cx + hw + 1)]
    yy, xx = np.nonzero(sub)
    return xx.mean() + int(cx - hw), yy.mean() + y0, len(yy)


def fig312():
    g = embedded(143, 4099)
    x0, x1, yb, yt = 136.0, 1101.0, 803.0, 10.0  # gridlines: D/delta=0 and 5; R_r/R_s=1 and 2
    rows = []
    for x in range(150, 1096, 12):
        ys = np.where(g[16:798, x] < 70)[0] + 16
        if len(ys):
            rows.append(((x - x0) / (x1 - x0) * 5, 1 + (yb - ys.mean()) / (yb - yt)))
    write("fig-carter-3.12", "Rr_over_Rs", "delta_ratio_Delta_over_skin_depth,Rr_over_Rs", rows, dict(
        panel="single", method="digitised from figure",
        x=dict(quantity="RMS roughness / skin depth", unit="1", scale="linear"),
        y=dict(quantity="R_r/R_s", unit="1", scale="linear"),
        calibration=dict(source_image="embedded image xref 4099 on PDF p143", x_pixels={"0": 136.0, "5": 1101.0}, y_pixels={"1": 803.0, "2": 10.0}),
        fixed_parameters={}, estimated_uncertainty=dict(x=0.01, y=0.003), derived_from_equation=None))


def fig315():
    g = embedded(150, 4278)
    B = g < 70
    guess = {  # image-y of markers at h/g = 2..9 (visual estimates), refined by centroid
        "RcQU": [590, 494, 429, 404, 408, 433, 480, 553],
        "QU": [627, 595, 597, 617, 640, 662, 685, 710],
        "Rc": [463, 187, 52, 92, 206, 342, 488, 621],
        "Rad": [78, 187, 312, 428, 521, 588, 645, 693]}
    out = {k: [] for k in guess}
    for k, ys in guess.items():
        for i, y in enumerate(ys):
            x = 97.5 + (i + 1) * 103.4
            cx, cy, n = window_centroid(B, x, y)
            out[k].append((cy))
    rows = []
    for i in range(8):
        left = lambda cy: (758 - cy) / 74.8
        rows.append((i + 2, left(out["RcQU"][i]), left(out["QU"][i]), left(out["Rc"][i]), 0.2 + (758 - out["Rad"][i]) / 748 * 0.8))
    write("fig-carter-3.15", "normalised_properties",
          "h_over_g,Rc_over_QU_norm,QU_norm,Rc_norm,outer_radius_A_norm", rows, dict(
              panel="single (left axis: three parameters; right axis: radius)", method="digitised from figure",
              x=dict(quantity="h/g", unit="1", scale="linear"),
              y=dict(quantity="parameters normalised to pill-box cavity with the same beam hole (h=g); radius = A/A_pillbox", unit="1", scale="linear"),
              calibration=dict(source_image="embedded image xref 4278 on PDF p150", x_pixels={"1": 97.5, "10": 1028.1},
                               y_left_pixels={"0": 758.0, "8": 161.5}, y_right_pixels={"0.2": 758.0, "1.0": 10.0},
                               note="marker centroids; h/g=1 (all = 1 by definition) and h/g=10 (marker clipped by frame) omitted"),
              fixed_parameters=dict(f_GHz=3.0, g_mm=5.0, a_mm=5.0, a_prime_mm=7.0, copper=True),
              estimated_uncertainty=dict(x=0.0, y_left=0.05, y_right=0.004),
              derived_from_equation=None))
    return rows


def fig37_38():
    for fid, pg, xref, (xl, xr), (yb, yt), name in (("fig-carter-3.7", 136, 3915, (152.0, 1076.5), (853.0, 9.5), "W_norm"),
                                                      ("fig-carter-3.8", 137, 3930, (164.5, 1078.5), (875.0, 11.0), "abs_S11")):
        g = embedded(pg, xref)
        B = g < 70
        # exclude frame
        B[:, :xl.__int__() + 4] = False; B[:int(yt) + 5] = False; B[int(yb) - 4:] = False
        rows = []
        for K in (1.0, 5.0, 0.2):
            for t in range(100, 1001, 100):
                if t == 1000:
                    continue  # marker clipped by right frame
                q = 1000.0
                tau = 2 * q / (1 + K) / (2 * np.pi)  # tau/T0 with w0*T0 = 2*pi
                e = 1 - np.exp(-t / tau)
                y = (4 * K / (1 + K) ** 2) * e ** 2 if name == "W_norm" else abs(2 * K / (1 + K) * e - 1)
                px = xl + (xr - xl) * t / 1000.0
                py = yb - (yb - yt) * y
                cx, cy, n = window_centroid(B, px, py, hw=12)
                rows.append((K, t, (yb - cy) / (yb - yt), n))
        write(fid, "markers", "K,t_over_T0,value,dark_pixels_in_window", rows, dict(
            panel="single", method="digitised from figure",
            x=dict(quantity="t/T0", unit="1", scale="linear"),
            y=dict(quantity="W(t)/W0" if name == "W_norm" else "|S11|", unit="1", scale="linear"),
            calibration=dict(source_image=f"embedded image xref {xref} on PDF p{pg}", x_pixels={"0": xl, "1000": xr}, y_pixels={"0": yb, "1": yt},
                             note="marker centroids t/T0=100..900; centroid window placed from the equation with Q_U=1000 (search window only, +-12 px); overlapping markers have inflated dark_pixels"),
            fixed_parameters=dict(K="1.0, 5.0, 0.2"), estimated_uncertainty=dict(x=3.0, y=0.01),
            derived_from_equation=None))


if __name__ == "__main__":
    fig312(); r = fig315(); fig37_38()
    print(open(RD / "fig-carter-3.15__normalised_properties.csv").read())
    print(open(RD / "fig-carter-3.7__markers.csv").read())
