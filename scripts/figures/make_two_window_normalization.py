"""Two-window continuum normalization of the solar Fe I 615.162 nm region."""

import matplotlib.pyplot as plt
import numpy as np

from figdata import load_harps, select_rounded
from style import BLUE, GOLD, INK, RED, apply_style, panel_title, save, style_axis

apply_style()

raw = load_harps("Sun_HARPS_1_R42K.txt.gz")
wave, flux = raw["waveobs"], raw["flux"]

# The worked example keeps the 141 samples rounded to 0.001 nm between
# 615.090 and 615.230 nm.
m_all = select_rounded(wave, 615.090, 615.230)
w = wave[m_all]
f = flux[m_all]

m1 = select_rounded(w, 615.112, 615.132)
m2 = select_rounded(w, 615.192, 615.212)
x1, x2 = w[m1].mean(), w[m2].mean()
y1, y2 = f[m1].mean(), f[m2].mean()
baseline = y1 + (y2 - y1) * (w - x1) / (x2 - x1)
norm = f / baseline

m_int = select_rounded(w, 615.132, 615.192)
ew = np.trapezoid(1.0 - norm[m_int], w[m_int]) * 10000.0
ic = int(np.argmin(np.abs(w - 615.162)))

fig, (ax1, ax2) = plt.subplots(
    2,
    1,
    figsize=(9.2, 6.8),
    sharex=True,
    gridspec_kw={"height_ratios": [1.25, 1.0]},
    layout="constrained",
)

# Top: raw flux, windows, window means and straight baseline.
ax1.plot(w, f, color=INK, lw=1.0, label="Observed flux")
ax1.axvspan(w[m1][0], w[m1][-1], color=GOLD, alpha=0.18, lw=0)
ax1.axvspan(w[m2][0], w[m2][-1], color=BLUE, alpha=0.14, lw=0)
ax1.plot([x1, x2], [y1, y2], color=GOLD, lw=1.4, zorder=4)
ax1.plot([x1, x2], [y1, y2], "o", color=GOLD, ms=5, zorder=5)
ax1.vlines([x1, x2], 0.0, [y1, y2], color=GOLD, lw=0.8, ls=":")
ax1.annotate(
    "window 1\n21 points",
    xy=(x1, y1),
    xytext=(615.102, 45500),
    color=INK,
    fontsize=12.5,
    ha="center",
    va="center",
    arrowprops=dict(
        arrowstyle="->", color=GOLD, lw=0.9, shrinkA=3, shrinkB=6, mutation_scale=11
    ),
)
ax1.annotate(
    "window 2\n21 points",
    xy=(x2, y2),
    xytext=(615.218, 45500),
    color=INK,
    fontsize=12.5,
    ha="center",
    va="center",
    arrowprops=dict(
        arrowstyle="->", color=BLUE, lw=0.9, shrinkA=3, shrinkB=6, mutation_scale=11
    ),
)
ax1.text(
    0.5 * (x1 + x2),
    43700,
    f"line between window means\n{y1:.2f} → {y2:.2f}",
    color=GOLD,
    fontsize=12.5,
    ha="center",
    va="bottom",
    bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="none", alpha=0.92),
)
ax1.set_ylabel("Flux [counts]")
ax1.set_ylim(32000, 47500)
ax1.set_yticks([33000, 36000, 39000, 42000, 45000])
panel_title(ax1, "Raw flux and the two continuum windows")
style_axis(ax1)

# Bottom: normalized flux with integration window shaded.
ax2.plot(w, norm, color=INK, lw=1.0)
ax2.axhline(1.0, color=INK, lw=0.7, ls=":", alpha=0.8)
ax2.axvspan(w[m_int][0], w[m_int][-1], color=BLUE, alpha=0.10, lw=0)
ax2.axvspan(w[m1][0], w[m1][-1], color=GOLD, alpha=0.09, lw=0)
ax2.axvspan(w[m2][0], w[m2][-1], color=GOLD, alpha=0.09, lw=0)
ax2.plot(w[ic], norm[ic], "o", color=GOLD, ms=5)
ax2.annotate(
    f"615.162 nm\nnormalized flux = {norm[ic]:.3f}",
    xy=(w[ic], norm[ic]),
    xytext=(615.180, 0.78),
    color=INK,
    fontsize=12.5,
    ha="left",
    va="center",
    arrowprops=dict(
        arrowstyle="->", color=GOLD, lw=0.9, shrinkA=3, shrinkB=6, mutation_scale=11
    ),
)
ax2.text(
    0.99,
    0.06,
    f"EW (615.132–615.192 nm) = {ew:.1f} mÅ",
    transform=ax2.transAxes,
    color=INK,
    fontsize=12.5,
    ha="right",
    va="bottom",
    bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="none", alpha=0.92),
)
ax2.set_ylabel("Normalized flux")
ax2.set_xlabel("Wavelength [nm]")
ax2.set_ylim(0.60, 1.04)
ax2.set_xlim(615.085, 615.235)
panel_title(ax2, "Normalized flux (two-window continuum)")
style_axis(ax2)

save(fig, "two_window_normalization.png")
print(f"window means: {y1:.6f}, {y2:.6f}; center baseline={baseline[ic]:.6f}; norm={norm[ic]:.6f}; EW={ew:.4f} mÅ")
