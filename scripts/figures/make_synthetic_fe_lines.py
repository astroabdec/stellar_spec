"""Three synthetic spectra around the two Fe I teaching lines."""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from style import BLUE, GOLD, GRAY, INK, ROOT, apply_style, panel_title, save, style_axis

apply_style()

df = pd.read_csv(ROOT / "tutorials" / "iron_demo.csv")
w = df["wavelength_nm"].to_numpy()
centers = [600.0, 601.0]
colors = {"A": GRAY, "B": BLUE, "C": GOLD}
offsets = {"A": 0.0, "B": 0.0, "C": 0.0}

fig, axes = plt.subplots(1, 2, figsize=(9.4, 4.8), sharey=True, layout="constrained")
for ax, center, title in zip(
    axes,
    centers,
    ["600 nm line (low excitation)", "601 nm line (high excitation)"],
):
    m = np.abs(w - center) < 0.03
    for label in ("A", "B", "C"):
        ax.plot(
            w[m],
            df[label].to_numpy()[m],
            color=colors[label],
            lw=1.8,
            label=label,
        )
    panel_title(ax, title)
    style_axis(ax)
    ax.set_xlabel("Wavelength [nm]")
    ax.set_xlim(center - 0.018, center + 0.018)
    ax.set_ylim(0.86, 1.007)
    ax.set_xticks(
        [center - 0.01, center, center + 0.01],
        labels=[f"{center - 0.01:.2f}", f"{center:.2f}", f"{center + 0.01:.2f}"],
    )

axes[0].set_ylabel("Normalized flux")
handles, labels = axes[0].get_legend_handles_labels()
fig.legend(
    handles,
    ["A (reference)", "B (Fe/H doubled)", "C (excitation temperature raised)"],
    loc="outside lower center",
    ncol=3,
    frameon=False,
)
save(fig, "synthetic_fe_lines.png")

for center in centers:
    m = np.abs(w - center) < 0.03
    print(center, {k: round(float(df[k].to_numpy()[m].min()), 5) for k in "ABC"})
