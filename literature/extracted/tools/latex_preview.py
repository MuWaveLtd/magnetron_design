"""Render a LaTeX math string with matplotlib mathtext so it can be compared by eye with the source crop.

  python latex_preview.py '<latex without $$>' out.png

mathtext is a LaTeX subset (\\frac, \\sqrt, \\left/\\right, sub/superscripts, Greek, \\mathrm, \\ln, \\exp, \\sin ...).
No aligned/array environments, \\dfrac, \\boldsymbol or \\text: write long equations as several lines (several calls).
A render failure usually means unsupported syntax, not a wrong equation.
"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

latex, out = sys.argv[1], sys.argv[2]
fig = plt.figure(figsize=(8, 1.4), dpi=200)
fig.text(0.02, 0.5, f"${latex}$", fontsize=20, va="center")
fig.savefig(out)
print(out)
