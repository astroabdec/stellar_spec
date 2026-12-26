"""Classic AFS continuum normalization of two solar spectral segments."""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FormatStrFormatter, MultipleLocator
from pyafs import afs

from figdata import load_harps, select_rounded
from style import BLUE, GOLD, INK, RED, apply_style, save, style_axis

apply_style()

raw = load_harps("Sun_HARPS_1_R42K.txt.gz")


def fit_segment(lo, hi):
    """Fit one contiguous segment with classic AFS; pyAFS expects angstroms."""
    m = (raw["waveobs"] >= lo) & (raw["waveobs"] <= hi) & (raw["flux"] > 0)
    wave_nm = raw["waveobs"][m]
    fit = afs(
        wave_nm * 10.0,
        raw["flux"][m],
        raw["err"][m],
        mode="classic",
    )
    return wave_nm, raw["flux"][m], fit


na_w, na_flux, na_fit = fit_segment(585.0, 593.0)
fe_w, fe_flux, fe_fit = fit_segment(610.0, 620.0)

# Zoomed Na D doublet.
na_zoom = (na_w >= 588.80) & (na_w <= 589.80)
na_zw = na_w[na_zoom]
na_zf = na_fit.norm_flux[na_zoom]
na_left = na_zw < 589.3
i2 = np.where(na_left)[0][np.argmin(na_zf[na_left])]
i1 = np.where(~na_left)[0][np.argmin(na_zf[~na_left])]

# Fe I 615.162 nm profile and equivalent width over 615.132-615.192 nm.
fe_zoom = (fe_w >= 615.08) & (fe_w <= 615.24)
fe_zw = fe_w[fe_zoom]
fe_zf = fe_fit.norm_flux[fe_zoom]
ife = int(np.argmin(fe_zf))
ew_mask = select_rounded(fe_w, 615.132, 615.192)
fe_ew = np.trapezoid(1.0 - fe_fit.norm_flux[ew_mask], fe_w[ew_mask]) * 10000.0

fig, axes = plt.subplots(
    2,
    2,
    figsize=(9.9, 7.7),
    layout="constrained",
    gridspec_kw={"width_ratios": [1.13, 1.0]},
)
(ax_na, ax_na_zoom), (ax_fe, ax_fe_zoom) = axes
fig.get_layout_engine().set(h_pad=0.06, w_pad=0.08)


def plot_continuum(ax, wave, flux, fit, zoom, title):
    ax.plot(wave, flux, color=INK, lw=0.65, label="Observed", zorder=2)
    ax.plot(
        wave,
        fit.diagnostics.initial_blaze,
        color=BLUE,
        lw=1.15,
        ls="--",
        label="First-pass fit",
        zorder=3,
    )
    ax.plot(
        wave,
        fit.blaze,
        color=GOLD,
        lw=1.3,
        label="Classic AFS fit",
        zorder=4,
    )
    selected = fit.continuum_mask
    ax.scatter(
        wave[selected],
        flux[selected],
        s=8.0,
        color=RED,
        edgecolors="white",
        linewidths=0.25,
        label="Selected pixels",
        zorder=5,
    )
    ax.axvspan(zoom[0], zoom[1], color=BLUE, alpha=0.10, lw=0, zorder=1)
    ax.set_title(title, loc="left", fontsize=13.8, fontweight="bold", pad=7)
    ax.set_xlabel("Wavelength [nm]")
    ax.set_ylabel("Observed flux [counts]")
    style_axis(ax)


plot_continuum(ax_na, na_w, na_flux, na_fit, (588.80, 589.80), "(a) Na D region, 585–593 nm")
plot_continuum(ax_fe, fe_w, fe_flux, fe_fit, (615.08, 615.24), "(c) Fe I region, 610–620 nm")
ax_na.set_ylim(5000, 45500)
ax_fe.set_ylim(12000, 47000)
handles, labels = ax_na.get_legend_handles_labels()
fig.legend(
    handles,
    labels,
    loc="outside lower center",
    ncol=4,
    fontsize=12.0,
    borderpad=0.3,
    columnspacing=1.0,
    handlelength=1.5,
    handletextpad=0.5,
)

# Na D normalized zoom.
ax_na_zoom.axhline(1.0, color=INK, lw=0.8, ls=":", alpha=0.85, zorder=1)
ax_na_zoom.plot(na_zw, na_zf, color=INK, lw=1.15, zorder=3)
for idx in (i2, i1):
    ax_na_zoom.plot(na_zw[idx], na_zf[idx], "o", color=GOLD, ms=4.2, zorder=5)
ax_na_zoom.annotate(
    f"D2  min = {na_zf[i2]:.3f}",
    xy=(na_zw[i2], na_zf[i2]),
    xytext=(589.05, 0.49),
    color=INK,
    fontsize=12.5,
    ha="left",
    va="center",
    arrowprops=dict(
        arrowstyle="->", color=GOLD, lw=0.95, shrinkA=3, shrinkB=5, mutation_scale=11
    ),
    bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="none", alpha=0.92),
)
ax_na_zoom.annotate(
    f"D1  min = {na_zf[i1]:.3f}",
    xy=(na_zw[i1], na_zf[i1]),
    xytext=(589.05, 0.27),
    color=INK,
    fontsize=12.5,
    ha="left",
    va="center",
    arrowprops=dict(
        arrowstyle="->", color=GOLD, lw=0.95, shrinkA=3, shrinkB=5, mutation_scale=11
    ),
    bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="none", alpha=0.92),
)
ax_na_zoom.set_xlim(588.78, 589.82)
ax_na_zoom.set_ylim(0.02, 1.09)
ax_na_zoom.set_title("(b) Normalized Na D profiles", loc="left", fontsize=13.8, fontweight="bold", pad=7)
ax_na_zoom.set_xlabel("Wavelength [nm]")
ax_na_zoom.set_ylabel("Normalized flux")
style_axis(ax_na_zoom)

# Fe I normalized zoom.
ax_fe_zoom.axhline(1.0, color=INK, lw=0.8, ls=":", alpha=0.85, zorder=1)
ax_fe_zoom.plot(fe_zw, fe_zf, color=INK, lw=1.15, zorder=3)
ax_fe_zoom.plot(fe_zw[ife], fe_zf[ife], "o", color=GOLD, ms=4.2, zorder=5)
ax_fe_zoom.annotate(
    f"min = {fe_zf[ife]:.3f}",
    xy=(fe_zw[ife], fe_zf[ife]),
    xytext=(fe_zw[ife], 0.710),
    color=INK,
    fontsize=12.5,
    ha="center",
    va="center",
    arrowprops=dict(
        arrowstyle="->", color=GOLD, lw=0.95, shrinkA=2, shrinkB=5, mutation_scale=11
    ),
)
ax_fe_zoom.text(
    0.98,
    0.965,
    f"EW = {fe_ew:.1f} mÅ",
    transform=ax_fe_zoom.transAxes,
    color=INK,
    fontsize=12.5,
    va="top",
    ha="right",
)
ax_fe_zoom.set_xlim(615.08, 615.24)
ax_fe_zoom.set_ylim(0.67, 1.085)
ax_fe_zoom.xaxis.set_major_locator(MultipleLocator(0.04))
ax_fe_zoom.xaxis.set_major_formatter(FormatStrFormatter("%.2f"))
ax_fe_zoom.set_title("(d) Normalized Fe I 615.162 nm", loc="left", fontsize=13.8, fontweight="bold", pad=7)
ax_fe_zoom.set_xlabel("Wavelength [nm]")
ax_fe_zoom.set_ylabel("Normalized flux")
style_axis(ax_fe_zoom)

save(fig, "afs_classic_profiles.png")

print(
    "Na D:",
    f"selected={na_fit.continuum_mask.sum()}/{len(na_w)}",
    f"vertices={na_fit.vertex_mask.sum()}",
    f"D2={na_zf[i2]:.4f} at {na_zw[i2]:.3f} nm",
    f"D1={na_zf[i1]:.4f} at {na_zw[i1]:.3f} nm",
)
print(
    "Fe I:",
    f"selected={fe_fit.continuum_mask.sum()}/{len(fe_w)}",
    f"vertices={fe_fit.vertex_mask.sum()}",
    f"min={fe_zf[ife]:.4f} at {fe_zw[ife]:.3f} nm",
    f"EW={fe_ew:.2f} mA",
)
print("pyAFS", na_fit.version, "modes", na_fit.config.mode, fe_fit.config.mode)
