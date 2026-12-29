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
