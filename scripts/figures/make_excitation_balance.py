"""Schematic excitation-balance diagnostic for Fe I lines."""

import matplotlib.pyplot as plt
import numpy as np

from style import BLUE, GOLD, GRAY, INK, apply_style, panel_title, save, style_axis

apply_style()

e = np.linspace(0.8, 5.0, 9)
k_ln10 = 8.617333262e-5 * np.log(10.0) * 1.0  # eV per K
t_star = 5800.0
slope_cool = 5040.0 * (1.0 / 5300.0 - 1.0 / t_star)   # positive, dex per eV
slope_hot = 5040.0 * (1.0 / 6400.0 - 1.0 / t_star)    # negative, dex per eV

rng = np.random.default_rng(7)
scatter = 0.015

fig, ax = plt.subplots(figsize=(8.6, 5.3), layout="constrained")
ax.axhline(0.0, color=INK, lw=0.8, ls=":")
x_line = np.linspace(0.6, 5.2, 100)
ax.plot(x_line, slope_cool * x_line, color=GOLD, lw=1.6)
ax.plot(x_line, 0.0 * x_line, color=INK, lw=1.4)
ax.plot(x_line, slope_hot * x_line, color=BLUE, lw=1.6)

ax.plot(e, slope_cool * e + rng.normal(0, scatter, e.size), "o", color=GOLD, ms=4.5)
ax.plot(e, rng.normal(0, scatter, e.size), "o", color=INK, ms=4.5)
ax.plot(e, slope_hot * e + rng.normal(0, scatter, e.size), "o", color=BLUE, ms=4.5)

ax.text(
    x_line[-1] + 0.12,
    0.41,
    "model too cool\npositive slope\n→ try hotter",
    color=GOLD,
    fontsize=12.5,
    va="center",
    ha="left",
)
ax.text(
    x_line[-1] + 0.12,
    0.0,
    "matched temperature\nflat within errors",
    color=INK,
    fontsize=12.5,
    va="center",
    ha="left",
)
ax.text(
    x_line[-1] + 0.12,
    -0.40,
    "model too hot\nnegative slope\n→ try cooler",
    color=BLUE,
    fontsize=12.5,
    va="center",
    ha="left",
)

ax.set_xlim(0.55, 8.1)
ax.set_ylim(-0.52, 0.52)
ax.set_xlabel("Lower-level excitation energy [eV]")
ax.set_ylabel(r"Relative iron abundance [dex]")
panel_title(ax, "Excitation balance of Fe I lines (schematic)")
style_axis(ax, grid_axis="both")
save(fig, "excitation_balance.png")
print("slopes per eV:", slope_cool, slope_hot)
