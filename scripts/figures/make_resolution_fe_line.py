"""Fe I 615.162 nm at original and R = 42,000 resolution."""

import matplotlib.pyplot as plt
import numpy as np

from figdata import load_harps, select_rounded
from style import BLUE, GOLD, INK, apply_style, panel_title, save, style_axis

apply_style()


def ew_mA(wave, flux, lo=615.132, hi=615.192):
    m = select_rounded(wave, lo, hi)
    return np.trapezoid(1.0 - flux[m], wave[m]) * 10000.0


rmax = load_harps("Sun_HARPS_1_RmaxNorm.txt.gz")
r42 = load_harps("Sun_HARPS_1_R42KNorm.txt.gz")

lo, hi = 615.115, 615.210
m1 = (rmax["waveobs"] >= lo) & (rmax["waveobs"] <= hi)
m2 = (r42["waveobs"] >= lo) & (r42["waveobs"] <= hi)

w1, f1 = rmax["waveobs"][m1], rmax["flux"][m1]
w2, f2 = r42["waveobs"][m2], r42["flux"][m2]

i1 = int(np.argmin(f1))
i2 = int(np.argmin(f2))
ew1 = ew_mA(rmax["waveobs"], rmax["flux"])
ew2 = ew_mA(r42["waveobs"], r42["flux"])

fig, ax = plt.subplots(figsize=(9.2, 4.7), layout="constrained")
ax.plot(w1, f1, color=GOLD, lw=1.5, label=f"R_max (library): min {f1[i1]:.3f}, EW {ew1:.1f} mÅ")
ax.plot(w2, f2, color=BLUE, lw=1.5, label=f"R = 42,000: min {f2[i2]:.3f}, EW {ew2:.1f} mÅ")
ax.axhline(1.0, color=INK, lw=0.7, ls=":", alpha=0.8)

ax.plot(w1[i1], f1[i1], "o", color=GOLD, ms=5, zorder=5)
ax.plot(w2[i2], f2[i2], "o", color=BLUE, ms=5, zorder=5)
ax.annotate(
    "",
    xy=(w1[i1], f1[i1]),
    xytext=(w2[i2], f2[i2]),
    arrowprops=dict(arrowstyle="<->", color=INK, lw=0.9, shrinkA=5, shrinkB=5),
)
ax.text(
    615.178,
    0.735,
    f"Δ = {f2[i2] - f1[i1]:.3f}",
    color=INK,
    fontsize=12.5,
    va="center",
    ha="left",
    bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.9),
)

ax.set_xlim(lo, hi)
ax.set_ylim(0.61, 1.03)
ax.set_xlabel("Wavelength [nm]")
ax.set_ylabel("Normalized flux")
panel_title(ax, "Fe I 615.162 nm at two resolutions")
style_axis(ax)
ax.legend(loc="lower left", bbox_to_anchor=(0.015, 0.03), framealpha=0.95)
save(fig, "resolution_fe_line.png")
print(f"Rmax: min={f1[i1]:.6f} EW={ew1:.4f}; R42: min={f2[i2]:.6f} EW={ew2:.4f}")
