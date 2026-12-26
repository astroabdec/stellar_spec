"""Illustrative curve of growth from a simple Voigt absorption model."""

import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import quad
from scipy.special import voigt_profile

from style import BLUE, GOLD, GRAY, INK, apply_style, panel_title, save, style_axis

apply_style()

def equivalent_width(strength):
    # Symmetry lets us integrate both wings without a fixed wavelength cutoff.
    def depth(x):
        return -np.expm1(-strength * voigt_profile(x, 1.0, 0.35))

    return 2 * quad(depth, 0, np.inf, epsabs=1e-11)[0]


a = np.logspace(-3, 4, 260)
w = np.array([equivalent_width(ai) for ai in a])

fig, ax = plt.subplots(figsize=(8.8, 5.0), layout="constrained")
ax.loglog(a, w, color=BLUE, lw=1.8)
ax.set_xlim(8e-4, 1.4e4)
ax.set_ylim(4e-4, 7e2)
ax.grid(True, which="major", axis="both")
ax.set_axisbelow(True)
ax.tick_params(which="both", direction="in", pad=6)

text_box = dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.92)
ax.text(
    2.0e-3,
    0.18,
    "weak lines\nW ∝ N",
    color=INK,
    fontsize=12.5,
    ha="left",
    va="bottom",
    bbox=text_box,
)
ax.text(
    0.55,
    8.5,
    "saturated core\nslow growth",
    color=INK,
    fontsize=12.5,
    ha="left",
    va="bottom",
    bbox=text_box,
)
ax.text(
    250,
    110,
    "damping wings\nW ∝ N$^{1/2}$",
    color=INK,
    fontsize=12.5,
    ha="left",
    va="bottom",
    bbox=text_box,
)
ax.text(
    0.99,
    0.03,
    "Illustrative Voigt profile (σ = 1, γ = 0.35); scales are arbitrary.",
    transform=ax.transAxes,
    ha="right",
    va="bottom",
    color=INK,
    fontsize=12,
    bbox=text_box,
)

ax.set_xlabel("Column density parameter $a$ (log scale)")
ax.set_ylabel("Equivalent width $W$ (log scale)")
panel_title(ax, "Curve of growth: three regimes")
save(fig, "growth_curve.png")
