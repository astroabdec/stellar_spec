"""Plot the two public archive products used in resources/archives.md."""

from urllib.request import urlretrieve

import matplotlib.pyplot as plt
import numpy as np
from astropy.io import fits

from style import BLUE, DATA_CACHE, GOLD, INK, RED, apply_style, panel_title, save, style_axis


def cached(url):
    DATA_CACHE.mkdir(parents=True, exist_ok=True)
    path = DATA_CACHE / url.split("/")[-1]
    if not path.is_file():
        urlretrieve(url, path)
    return path


apply_style()
vega = cached("https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/CFHT/1116778i.fits")
data = fits.getdata(vega, 0)
fig, axes = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
for ax, row, title, ylabel, color in [
    (axes[0], 0, "Vega  ·  COL1–3", "Normalized intensity", BLUE),
    (axes[1], 3, "Vega  ·  COL4–6", "Intensity (file units)", INK),
]:
    wave, intensity, error = data[row:row + 3]
    # Adjacent orders overlap. Keep the first monotonic run across H alpha.
    indices = np.flatnonzero((wave >= 655) & (wave <= 657))
    first = np.split(indices, np.flatnonzero(np.diff(indices) > 1) + 1)[0]
    i = first[intensity[first].argmin()]
    print(title, i + 1, wave[i], intensity[i], error[i])
    ax.plot(wave[first], intensity[first], color=color, lw=1.3)
    ax.plot(wave[i], intensity[i], "o", color=RED)
    ax.annotate(f"{intensity[i]:.3f}", (wave[i], intensity[i]),
                xytext=(-12, 4), textcoords="offset points", ha="right", color=RED)
    ax.set(xlabel="Wavelength (nm)", ylabel=ylabel, xlim=(655, 657))
    ax.set_xticks([655, 655.5, 656, 656.5, 657])
    panel_title(ax, title)
    style_axis(ax)
save(fig, "archive_vega.png")

# Compare only the two ascending runs. A and B share the exposure.
wave, intensity, error = data[:3].astype(np.float64)
splits = np.flatnonzero(np.diff(wave) <= 0) + 1
orders = []
for group in np.split(np.arange(len(wave)), splits):
    if wave[group[0]] <= 655 and wave[group[-1]] >= 657:
        orders.append(group[(wave[group] >= 655) & (wave[group] <= 657)])
if len(orders) != 2:
    raise ValueError("Expected two overlapping orders in CFHT 1116778i")

fig, (full, detail) = plt.subplots(1, 2, figsize=(10.4, 4.6), layout="constrained",
                                   gridspec_kw={"width_ratios": [1.2, 1]})
for tag, group, color in zip("AB", orders, (BLUE, GOLD)):
    x, f, e = wave[group], intensity[group], error[group]
    if not (np.isfinite(f + e).all() and (e > 0).all()):
        raise ValueError("Recheck the flags before plotting")
    full.plot(x, f, lw=1.3, color=color, ls="-" if tag == "A" else "--")
    detail.plot(x, f, ".-", color=color, ms=6, lw=1, label=f"{tag}  ({len(x)} pts)")
    if tag == "A":
        inner = x[(x > 656.1) & (x < 656.4)]
        t = np.r_[656.1, inner, 656.4]
        full.fill_between(t, np.interp(t, x, f), 1, color=BLUE, alpha=.16)
full.set(xlim=(655, 657), ylim=(.12, 1.05), ylabel="Normalized intensity")
full.set_xticks([655, 655.5, 656, 656.5, 657])
full.axhline(1, color=INK, lw=.9, ls=":")
detail.set(xlim=(656.212, 656.288), ylim=(.182, .29))
detail.set_xticks([656.22, 656.25, 656.28])
detail.legend(loc="upper center", fontsize=10)
for ax, title in [(full, "Vega  ·  656.1–656.4 nm"), (detail, "Hα  ·  original samples")]:
    panel_title(ax, title)
    ax.ticklabel_format(axis="x", useOffset=False)
    ax.set_xlabel("Wavelength [nm]")
    style_axis(ax)
save(fig, "archive_vega_orders.png")
plt.close(fig)

irs = cached("https://irsa.ipac.caltech.edu/data/SPITZER/Enhanced/IRS/spectra/"
             "IRSX001800/r7459328/enhanced/SPITZER_S5_7459328_01_merge.tbl")
order, wave, flux, error, flag = np.loadtxt(irs, comments=["\\", "|"], unpack=True)
fig, ax = plt.subplots(figsize=(10, 4), layout="constrained")
for number, color in [(1, BLUE), (2, GOLD)]:
    keep = (order == number) & (flag == 0)
    ax.plot(wave[keep], flux[keep], ".", ms=5, color=color, label=f"order = {number}")
marked = flag != 0
ax.scatter(wave[marked], flux[marked], s=60, facecolors="none", edgecolors=RED,
           linewidths=1.5, label="bit-flag ≠ 0", zorder=4)
ax.set(xlabel="Wavelength (µm)", ylabel="Flux density (Jy)")
panel_title(ax, "HD 268835  ·  Spitzer / IRS")
ax.legend(loc="lower right", frameon=False)
style_axis(ax)
save(fig, "archive_irs.png")
