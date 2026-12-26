"""Reproduce the Fe I measurements in tutorials/observed_synthetic.md."""

import matplotlib.pyplot as plt
import numpy as np

from figdata import load_benchmark, select_rounded
from style import BLUE, GOLD, RED, INK, apply_style, panel_title, save, style_axis


def profile(source):
    data = load_benchmark(f"Sun_{source}_R42KNorm.txt.gz")
    wave = data["waveobs"]
    mask = select_rounded(wave, 615.132, 615.192)
    wave, flux = wave[mask], data["flux"][mask]
    if len(wave) != 61 or not np.allclose(np.diff(wave), 0.001):
        raise ValueError(f"Unexpected wavelength grid for {source}")
    return wave, flux


def measure(wave, flux):
    """Interpolate the first half-depth crossing on either side of the minimum."""
    i = int(np.argmin(flux))
    half = (1 + flux[i]) / 2

    def crossing(step):
        j = i
        while 0 <= j + step < len(flux):
            k = j + step
            if flux[k] >= half:
                fraction = (half - flux[j]) / (flux[k] - flux[j])
                return wave[j] + fraction * (wave[k] - wave[j])
            j = k
        raise ValueError("Half-depth crossing outside the integration window")

    width_pm = (crossing(1) - crossing(-1)) * 1000
    ew_ma = np.trapezoid(1 - flux, wave) * 10000
    return wave[i], flux[i], width_pm, ew_ma


if __name__ == "__main__":
    apply_style()
    fig, (top, bottom) = plt.subplots(
        2, 1, sharex=True, height_ratios=[2, 1], figsize=(9, 6), layout="constrained"
    )
    wave, observed = profile("HARPS_1")
    top.plot(wave, observed, color=BLUE, lw=2.5, label="HARPS")
    print("Source, wavelength [nm], minimum, FWHM [pm], EW [mÅ]")
    print("HARPS", *measure(wave, observed))
    for source, label, color, line in [
        ("NARVAL_1", "NARVAL", GOLD, "--"),
        ("synthetic_turbospectrum", "Turbospectrum", RED, ":"),
    ]:
        x, flux = profile(source)
        if not np.allclose(x, wave, rtol=0, atol=1e-8):
            raise ValueError(f"Align the {source} wavelength grid before subtraction")
        print(label, *measure(x, flux))
        top.plot(wave, flux, color=color, ls=line, lw=2.2, label=label)
        bottom.plot(wave, observed - flux, color=color, ls=line, lw=2.2)
    for ax, level in [(top, 1), (bottom, 0)]:
        ax.axhline(level, color=INK, lw=0.8)
        style_axis(ax)
    panel_title(top, "Solar Fe I 615.162 nm  |  R = 42,000")
    top.set_ylabel("Normalized flux")
    top.legend(loc="lower left")
    bottom.set_ylabel("HARPS − other")
    bottom.set_xlabel("Wavelength [nm]")
    bottom.ticklabel_format(axis="x", useOffset=False)
    save(fig, "profile_comparison.png")
