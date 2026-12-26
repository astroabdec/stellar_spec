"""Equivalent width as the integration window widens (tutorials/README.md)."""

import matplotlib.pyplot as plt
import numpy as np

from figdata import load_harps, select_rounded
from style import BLUE, GOLD, INK, apply_style, panel_title, save, style_axis

apply_style()

sun = load_harps("Sun_HARPS_1_R42KNorm.txt.gz")
wave, flux = sun["waveobs"], sun["flux"]

half_widths = [0.010, 0.020, 0.030, 0.040]
ew = []
for hw in half_widths:
    m = select_rounded(wave, 615.162 - hw, 615.162 + hw)
    ew.append(np.trapezoid(1.0 - flux[m], wave[m]) * 10000.0)
ew = np.array(ew)

fig, ax = plt.subplots(figsize=(8.4, 4.7), layout="constrained")
ax.plot(half_widths, ew, color=BLUE, lw=1.4, marker="o", ms=6, zorder=3)
ax.axhline(ew[2], color=GOLD, lw=0.9, ls="--")
ax.axvline(half_widths[2], color=GOLD, lw=0.9, ls="--")
for x, y in zip(half_widths, ew):
    offsets = {
        0.010: (-14, 12),
        0.020: (0, 11),
        0.030: (-2, 12),
        0.040: (0, 22),
    }
    ax.annotate(
        f"{y:.1f}",
        xy=(x, y),
        xytext=offsets[x],
        textcoords="offset points",
        ha="center",
        va="bottom",
        color=INK,
        fontsize=12.5,
        zorder=3,
        bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.9),
    )

ax.annotate(
    "61-pixel window",
    xy=(half_widths[2], ew[2]),
    xytext=(0.025, 44.5),
    color=GOLD,
    fontsize=12.5,
    ha="right",
    arrowprops=dict(
        arrowstyle="->", color=GOLD, lw=0.9, shrinkA=3, shrinkB=6, mutation_scale=11
    ),
)
ax.annotate(
    "extra wing points\nabove the continuum\nadd negative area",
    xy=(half_widths[3], ew[3]),
    xytext=(0.0315, 42.2),
    color=INK,
    fontsize=12.5,
    ha="left",
    va="center",
    arrowprops=dict(
        arrowstyle="->", color=BLUE, lw=0.9, shrinkA=3, shrinkB=6, mutation_scale=11
    ),
    bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="none", alpha=0.92),
)

ax.set_xlim(0.0065, 0.0435)
ax.set_ylim(33.5, 51.0)
ax.set_xticks(half_widths)
ax.set_xticklabels([f"{x:.3f}" for x in half_widths])
ax.set_xlabel("Window half-width around 615.162 nm [nm]")
ax.set_ylabel("Equivalent width [mÅ]")
panel_title(ax, "Equivalent width vs integration window")
style_axis(ax)
save(fig, "ew_windows.png")
print("half widths:", half_widths)
print("EW (mÅ):", np.round(ew, 3))
