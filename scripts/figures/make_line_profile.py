"""Line-profile anatomy on the solar Na I D2 line."""

import matplotlib.pyplot as plt
import numpy as np

from figdata import load_harps
from style import BLUE, GOLD, INK, RED, apply_style, panel_title, save, style_axis

apply_style()

sun = load_harps("Sun_HARPS_1_R42KNorm.txt.gz")
wave = sun["waveobs"]
flux = sun["flux"]

lo, hi = 588.86, 589.14
m = (wave >= lo) & (wave <= hi)
w, f = wave[m], flux[m]

imin = int(np.argmin(f))
wmin, fmin = w[imin], f[imin]
half = 1.0 - 0.5 * (1.0 - fmin)

# Walk outward to the half-depth crossings and interpolate linearly.
left = imin
while left > 0 and f[left] < half:
    left -= 1
right = imin
while right < len(f) - 1 and f[right] < half:
    right += 1


def crossing(x1, y1, x2, y2, y):
    return x1 + (x2 - x1) * (y - y1) / (y2 - y1)


x_left = crossing(w[left], f[left], w[left + 1], f[left + 1], half)
x_right = crossing(w[right - 1], f[right - 1], w[right], f[right], half)
fwhm = x_right - x_left
depth = 1.0 - fmin

fig, ax = plt.subplots(figsize=(9.2, 4.8), layout="constrained")
ax.plot(w, f, color=INK, lw=1.0)
ax.axhline(1.0, color=INK, lw=0.8, ls=":", alpha=0.8)
ax.axhline(half, color=GOLD, lw=0.9, ls="--")
ax.vlines([x_left, x_right], 0.02, half, color=GOLD, lw=0.8, ls=":", alpha=0.9)
ax.annotate(
    "",
    xy=(x_left, half),
    xytext=(x_right, half),
    arrowprops=dict(arrowstyle="<->", color=GOLD, lw=1.2, shrinkA=0, shrinkB=0),
)
ax.text(
    0.5 * (x_left + x_right),
    half + 0.035,
    f"FWHM = {fwhm:.3f} nm",
    color=GOLD,
    ha="center",
    va="bottom",
    fontsize=12,
    bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.9),
)
ax.plot(wmin, fmin, "o", color=GOLD, ms=5)
ax.annotate(
    f"line core\nmin = {fmin:.3f}\ndepth = {depth:.3f}",
    xy=(wmin, fmin),
    xytext=(589.040, 0.25),
    color=INK,
    fontsize=12.5,
    ha="left",
    va="center",
    arrowprops=dict(
        arrowstyle="->", color=GOLD, lw=1.0, shrinkA=4, shrinkB=6, mutation_scale=12
    ),
    bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="none", alpha=0.92),
)
left_wing_x = 588.930
right_wing_x = 589.070
ax.annotate(
    "line wing",
    xy=(left_wing_x, float(np.interp(left_wing_x, w, f))),
    xytext=(588.885, 0.42),
    color=INK,
    fontsize=12.5,
    ha="left",
    va="center",
    arrowprops=dict(
        arrowstyle="->", color=BLUE, lw=1.0, shrinkA=4, shrinkB=3, mutation_scale=12
    ),
    bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="none", alpha=0.92),
)
ax.annotate(
    "line wing",
    xy=(right_wing_x, float(np.interp(right_wing_x, w, f))),
    xytext=(589.105, 0.955),
    color=INK,
    fontsize=12.5,
    ha="center",
    va="center",
    arrowprops=dict(
        arrowstyle="->", color=BLUE, lw=1.0, shrinkA=4, shrinkB=3, mutation_scale=12
    ),
    bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="none", alpha=0.92),
)
ax.text(
    0.02,
    0.97,
    "continuum = 1",
    transform=ax.transAxes,
    color=INK,
    fontsize=12,
    va="top",
    ha="left",
)

ax.set_xlim(lo, hi)
ax.set_ylim(0.02, 1.08)
ax.set_xlabel("Wavelength [nm]")
ax.set_ylabel("Normalized flux")
panel_title(ax, "Anatomy of the solar Na I D2 line")
style_axis(ax)
save(fig, "line_profile.png")
print(f"center={wmin:.3f} min={fmin:.4f} half={half:.4f} fwhm={fwhm:.4f} left={x_left:.4f} right={x_right:.4f}")
