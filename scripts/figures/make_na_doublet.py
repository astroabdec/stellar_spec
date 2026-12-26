"""Solar Na I D doublet, replacing the ASCII sketch in basics/README.md."""

import matplotlib.pyplot as plt
import numpy as np

from figdata import load_harps, select_rounded
from style import BLUE, GOLD, INK, RED, apply_style, panel_title, save, style_axis

apply_style()

sun = load_harps("Sun_HARPS_1_R42KNorm.txt.gz")
wave = sun["waveobs"]
flux = sun["flux"]

window = select_rounded(wave, 588.7, 589.9)
w = wave[window]
f = flux[window]

# Minima on the left and right of 589.3 nm.
left = w < 589.3
right = ~left
i2 = np.where(left)[0][np.argmin(f[left])]
i1 = np.where(right)[0][np.argmin(f[right])]

fig, ax = plt.subplots(figsize=(9.4, 4.5), layout="constrained")
ax.plot(w, f, color=INK, lw=0.8, label="HARPS Sun, R = 42,000")
ax.axhline(1.0, color=INK, lw=0.7, ls=":", alpha=0.8)
ax.plot(w[i2], f[i2], "o", color=GOLD, ms=5.5, zorder=5)
ax.plot(w[i1], f[i1], "o", color=GOLD, ms=5.5, zorder=5)
ax.vlines([w[i2], w[i1]], 0.03, [f[i2], f[i1]], color=GOLD, lw=1.0, ls="--", alpha=0.9)

ax.annotate(
    f"Na I D2  {w[i2]:.3f} nm\nmin = {f[i2]:.3f}",
    xy=(w[i2], f[i2]),
    xytext=(588.71, 0.50),
    color=INK,
    fontsize=12.5,
    ha="left",
    va="top",
    arrowprops=dict(
        arrowstyle="->", color=GOLD, lw=1.0, shrinkA=4, shrinkB=6, mutation_scale=12
    ),
    bbox=dict(boxstyle="round,pad=0.35", fc="white", ec="none", alpha=0.92),
)
ax.annotate(
    f"Na I D1  {w[i1]:.3f} nm\nmin = {f[i1]:.3f}",
    xy=(w[i1], f[i1]),
    xytext=(589.63, 0.50),
    color=INK,
    fontsize=12.5,
    ha="left",
    va="top",
    arrowprops=dict(
        arrowstyle="->", color=GOLD, lw=1.0, shrinkA=4, shrinkB=6, mutation_scale=12
    ),
    bbox=dict(boxstyle="round,pad=0.35", fc="white", ec="none", alpha=0.92),
)

ax.set_xlim(588.68, 589.94)
ax.set_ylim(0.04, 1.06)
ax.set_xlabel("Wavelength [nm]")
ax.set_ylabel("Normalized flux")
panel_title(ax, f"Solar sodium D doublet ({w.size:,} samples)")
style_axis(ax)
ax.legend(loc="lower center", bbox_to_anchor=(0.5, 0.02))
save(fig, "na_doublet.png")
