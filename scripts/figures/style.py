"""Shared plotting style for stellar_spec figures.

Mirrors the look used in the pyAFS documentation:
white background, sparse horizontal grid, inward ticks, mono labels,
and a restrained four-colour palette.
"""

import os
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

INK = "#536579"
BLUE = "#007785"
GOLD = "#cf7619"
RED = "#bf3755"
GRAY = "#8a949c"
GRID = "#e7eaed"

ROOT = Path(__file__).resolve().parents[2]
FIGURES = ROOT / "assets" / "figures"
DATA_CACHE = Path(
    os.environ.get("STELLAR_SPEC_FIGURE_CACHE", Path.home() / ".cache" / "stellar_spec_figures")
)


def apply_style():
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans Mono",
            "font.size": 13,
            "axes.titlesize": 14.5,
            "axes.titleweight": "bold",
            "axes.labelsize": 13.5,
            "axes.edgecolor": INK,
            "axes.labelcolor": INK,
            "axes.linewidth": 0.8,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": False,
            "grid.color": GRID,
            "grid.linewidth": 0.8,
            "grid.alpha": 1.0,
            "xtick.color": INK,
            "ytick.color": INK,
            "xtick.labelsize": 12.5,
            "ytick.labelsize": 12.5,
            "xtick.direction": "in",
            "ytick.direction": "in",
            "xtick.major.size": 4,
            "ytick.major.size": 4,
            "xtick.major.width": 0.8,
            "ytick.major.width": 0.8,
            "legend.frameon": True,
            "legend.framealpha": 0.92,
            "legend.edgecolor": "#d5d9dd",
            "legend.fontsize": 12,
            "legend.handlelength": 1.5,
            "lines.solid_capstyle": "round",
            "savefig.facecolor": "white",
            "savefig.dpi": 300,
            "figure.facecolor": "white",
            "figure.dpi": 120,
            "mathtext.fontset": "dejavusans",
            "mathtext.default": "regular",
        }
    )


def style_axis(ax, grid_axis="y"):
    ax.grid(True, axis=grid_axis)
    ax.set_axisbelow(True)
    ax.tick_params(which="both", direction="in", pad=6)
    for label in ax.get_xticklabels() + ax.get_yticklabels():
        label.set_fontfamily("DejaVu Sans Mono")
    if grid_axis != "both":
        ax.grid(False, axis="x" if grid_axis == "y" else "y")


def panel_title(ax, text, pad=8):
    ax.set_title(text, loc="left", fontweight="bold", pad=pad)


def save(fig, name):
    FIGURES.mkdir(parents=True, exist_ok=True)
    out = FIGURES / name
    fig.savefig(out, dpi=300, bbox_inches="tight")
    print(out)
    plt.close(fig)
