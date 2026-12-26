"""Residual patterns from analysis/fitting.md, as a 2-column schematic."""

import matplotlib.pyplot as plt
import numpy as np

from style import BLUE, GOLD, GRAY, INK, RED, apply_style, panel_title, save, style_axis

apply_style()


def gauss(x, center=0.0, sigma=0.28):
    return np.exp(-0.5 * ((x - center) / sigma) ** 2)


x = np.linspace(-1.2, 1.2, 181)
model = 1.0 - 0.45 * gauss(x)

cases = []

# (a) velocity shift
obs_a = 1.0 - 0.45 * gauss(x, center=0.11)
cases.append(("Velocity shift", obs_a, model))

# (b) same area, broader/shallower profile
obs_b = 1.0 - 0.45 * (0.28 / 0.40) * gauss(x, sigma=0.40)
cases.append(("Wing / resolution mismatch", obs_b, model))

# (c) unmodeled narrow blend
obs_c = model - 0.11 * gauss(x, center=0.39, sigma=0.055)
cases.append(("Unmodeled narrow blend", obs_c, model))

# (d) constant additive background
obs_d = model + 0.035
cases.append(("Additive background", obs_d, model))

# (e) divide by a continuum overestimated by 3.5 percent
cases.append(("Continuum too high", model / 1.035, model))

fig, axes = plt.subplots(
    len(cases),
    2,
    figsize=(9.0, 11.8),
    sharex=True,
    gridspec_kw={"width_ratios": [1.35, 1.0]},
    layout="constrained",
)

for row, (label, obs, mod) in enumerate(cases):
    ax_main, ax_res = axes[row]
    resid = obs - mod

    ax_main.plot(x, obs, ".", color=GRAY, ms=3.2, label="Observed")
    ax_main.plot(x, mod, color=BLUE, lw=1.4, label="Model")
    ax_main.set_ylim(0.50, 1.08)
    ax_main.set_yticks([0.6, 0.8, 1.0])
    ax_main.set_ylabel("Relative flux")
    panel_title(ax_main, label)
    style_axis(ax_main)

    ax_res.axhline(0.0, color=INK, lw=0.8, ls=":")
    ax_res.plot(x, resid, color=GOLD, lw=1.3)
    ax_res.set_ylabel("Residual")
    lim = max(abs(resid).max() * 1.15, 0.02)
    ax_res.set_ylim(-lim, lim)
    if row == 0:
        ax_res.set_title("Observed − model", loc="left", fontweight="bold", pad=8)
    style_axis(ax_res)

for ax in axes[:, 1]:
    ax.yaxis.set_major_locator(plt.MaxNLocator(4))

for ax in axes[-1]:
    ax.set_xlabel("Wavelength offset [pixels]")
    ax.set_xlim(-1.2, 1.2)
    ax.set_xticks([-1, 0, 1])

handles, labels = axes[0][0].get_legend_handles_labels()
fig.legend(
    handles,
    labels,
    loc="outside upper center",
    ncol=2,
    frameon=False,
)
save(fig, "residual_patterns.png")
