"""Convolution broadens a line and keeps its equivalent width."""

import matplotlib.pyplot as plt
import numpy as np

from style import BLUE, GOLD, GRAY, INK, apply_style, panel_title, save, style_axis

apply_style()

v = np.linspace(-30, 30, 801)
sigma_int = 4.0
sigma_kernel = 7.0
sigma_obs = np.hypot(sigma_int, sigma_kernel)


def gaussian(x, sigma):
    return np.exp(-0.5 * (x / sigma) ** 2) / (np.sqrt(2 * np.pi) * sigma)


kernel = gaussian(v, sigma_kernel)
intrinsic_depth = 0.45 * gaussian(v, sigma_int)
observed_depth = 0.45 * gaussian(v, sigma_obs)
# depth profiles are normalized such that their integrals equal 0.45

fig, (ax_k, ax_p) = plt.subplots(
    1,
    2,
    figsize=(9.6, 4.8),
    gridspec_kw={"width_ratios": [1.0, 1.75]},
    layout="constrained",
)

ax_k.fill_between(v, kernel, color=GOLD, alpha=0.22)
ax_k.plot(v, kernel, color=GOLD, lw=1.6)
ax_k.set_xlim(-30, 30)
ax_k.set_ylim(0, 0.075)
ax_k.set_xlabel("Velocity offset [km s$^{-1}$]")
ax_k.set_ylabel("Kernel weight [s km$^{-1}$]")
ax_k.set_yticks([])
panel_title(ax_k, "Broadening kernel")
style_axis(ax_k)
ax_k.text(
    0.04,
    0.96,
    f"Gaussian, σ = {sigma_kernel:.0f} km/s\narea = 1",
    transform=ax_k.transAxes,
    va="top",
    ha="left",
    color=INK,
    fontsize=12.5,
)

ax_p.fill_between(v, 1 - observed_depth, 1, color=BLUE, alpha=0.16)
ax_p.plot(v, 1 - observed_depth, color=BLUE, lw=1.7, label="After convolution")
ax_p.plot(v, 1 - intrinsic_depth, color=INK, lw=1.2, ls="--", label="Intrinsic line")
ax_p.axhline(1.0, color=INK, lw=0.7, ls=":", alpha=0.8)
ax_p.set_xlim(-30, 30)
ax_p.set_ylim(0.94, 1.004)
ax_p.set_yticks([0.95, 0.96, 0.97, 0.98, 0.99, 1.00])
ax_p.set_xlabel("Velocity offset [km s$^{-1}$]")
ax_p.set_ylabel("Normalized flux")
panel_title(ax_p, "Same equivalent width, lower depth")
style_axis(ax_p)
ax_p.legend(loc="lower right", framealpha=0.95)
ax_p.text(
    0.03,
    0.06,
    f"FWHM {2.355 * sigma_int:.1f}→{2.355 * sigma_obs:.1f} km/s\narea (EW) unchanged",
    transform=ax_p.transAxes,
    color=INK,
    fontsize=12.5,
    ha="left",
    va="bottom",
    bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.92),
)

save(fig, "convolution_area.png")
area_int = np.trapezoid(intrinsic_depth, v)
area_obs = np.trapezoid(observed_depth, v)
print(f"area intrinsic={area_int:.6f}; observed={area_obs:.6f}; sigma_obs={sigma_obs:.3f}")
