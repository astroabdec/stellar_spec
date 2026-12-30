"""Local Fe I inversion, model shape and observed-minus-model residuals."""
import json
import os
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from figdata import load_benchmark, select_rounded
from style import BLUE, GOLD, INK, RED, apply_style, panel_title, save, style_axis

apply_style()
example = Path(__file__).resolve().parents[1] / "solar_iron" / "example"
results = Path(os.environ.get("STELLAR_SPEC_IRON_RESULT", str(example)))
grid = np.genfromtxt(results / "growth.csv", delimiter=",", names=True)
model = np.genfromtxt(results / "profile.csv", delimiter=",", names=True)
metrics = json.loads((results / "summary.json").read_text(encoding="utf8"))
solar = load_benchmark("Sun_HARPS_1_R42KNorm.txt.gz")
pick = select_rounded(solar["waveobs"], 615.132, 615.192)
wave = np.round(solar["waveobs"][pick], 3)
np.testing.assert_allclose(wave, model["air_nm"], rtol=0, atol=1e-7)
obs = solar["flux"][pick]
offset = np.rint((wave-615.162)*1000)
residual = obs-model["all"]
root, ew = metrics["root_A"], metrics["observed_mA"]
np.testing.assert_allclose(np.sqrt(np.mean(residual**2)), metrics["residual_rms"], atol=1e-7)

fig = plt.figure(figsize=(11.4, 5.55), layout="constrained")
gs = fig.add_gridspec(2, 2, width_ratios=(1, 1.18), height_ratios=(2.1, 1))
left = fig.add_subplot(gs[:, 0])
profile = fig.add_subplot(gs[0, 1])
res = fig.add_subplot(gs[1, 1], sharex=profile)
a = grid["A_Fe"]
left.plot(a, grid["W30_mA"], color=BLUE, lw=1.7, marker="o", ms=4)
left.axhline(ew, color=GOLD, ls="--", lw=1.3)
left.vlines(root, 30, ew, lw=1.1, ls=":", color=INK)
left.plot(root, ew, "o", ms=8, color=RED, zorder=5)
left.text(7.12, 70.5, f"Observed  {ew:.2f} mÅ", fontsize=12, color=GOLD)
left.text(7.12, 67, f"d log10 W / dA = {metrics['log_slope']:.3f}", fontsize=12, color=INK)
left.annotate(f"A(Fe) = {root:.3f}", (root, ew), xytext=(7.64, 38.0), fontsize=12,
              color=RED, ha="center", arrowprops=dict(arrowstyle="->", lw=1, color=RED))
left.set(xlim=(7.07, 7.93), ylim=(30, 75), xlabel="A(Fe) [dex]", ylabel="Window area [mÅ]")
left.set_xticks([7.1, 7.3, 7.5, 7.7, 7.9])
left.set_yticks([30, 40, 50, 60, 70])
panel_title(left, "Local curve of growth")
profile.plot(offset, model["all"], color=BLUE, lw=1.8, label="Synthesis")
profile.plot(offset, obs, "o", ms=3.5, color=GOLD, label="HARPS")
profile.set(xlim=(-31, 31), ylim=(.74, 1.035), ylabel="Normalized flux")
profile.tick_params(labelbottom=False)
profile.legend(loc="lower right", fontsize=10, frameon=False)
panel_title(profile, "Fe I  ·  same area, different shape")
res.axhline(0, color=INK, lw=1, ls="--")
res.plot(offset, 100*residual, color=RED, lw=1.3, marker=".", ms=4)
res.set(xlabel="Offset from 615.162 nm [pm]", ylabel="Residual [%]", ylim=(-1.9, 1.9))
res.set_xticks(np.arange(-30,31,10))
res.set_yticks([-1, 0, 1])
for ax in [left, profile, res]:
    style_axis(ax)
save(fig, "solar_iron.png")
