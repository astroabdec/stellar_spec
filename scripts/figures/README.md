# Figure scripts

For the full set, use Python ≥ 3.11, NumPy ≥ 2.0, Matplotlib, pandas and SciPy.
Only `make_afs_classic.py` needs pyAFS (install `pyafs-astro`, import `pyafs`).
The published AFS figure uses version 1.0.0 (commit `1df1f9a`) with `mode="classic"`.

Generate the custom figures used in `assets/figures/`:

```sh
cd scripts/figures
for script in make_*.py; do
    python "$script"
done
```

On first use, the scripts download HARPS, NARVAL and synthetic solar spectra from the Gaia FGK Benchmark Stars library.
`make_archives.py` also requires Astropy and retrieves the [two archive examples](../../resources/archives.md) from CADC and IRSA.
The default cache is `~/.cache/stellar_spec_figures`.
Set `STELLAR_SPEC_FIGURE_CACHE` to use another directory.
The spectra are not stored in this repository.
The synthetic Fe I exercise reads `tutorials/iron_demo.csv` directly.

| Script | Output | Notes |
| --- | --- | --- |
| `make_archives.py` | `archive_vega.png`, `archive_vega_orders.png`, `archive_irs.png` | Overlapping Hα orders in CFHT 1116778i and quality flags in Spitzer AOR 7459328 |
| `make_profile_comparison.py` | `profile_comparison.png` | Fe I profiles and residuals; prints minimum, FWHM and EW for three sources (NumPy ≥ 2.0) |
| `make_afs_classic.py` | `afs_classic_profiles.png` | pyAFS classic continuum and Na I / Fe I line profiles |
| `make_na_doublet.py` | `na_doublet.png` | sodium D doublet, 588.7–589.9 nm |
| `make_line_profile.py` | `line_profile.png` | D2 core, wings, FWHM |
| `make_resolution_fe_line.py` | `resolution_fe_line.png` | Rmax vs R = 42,000 Fe I 615.162 nm |
| `make_two_window_normalization.py` | `two_window_normalization.png` | two-window continuum and EW |
| `make_ew_windows.py` | `ew_windows.png` | EW vs integration window |
| `make_solar_iron.py` | `solar_iron.png` | Local curve of growth and profile residuals. Uses the [SPECTRUM results](../solar_iron/README.md) and HARPS 1. |
| `make_synthetic_fe_lines.py` | `synthetic_fe_lines.png` | A/B/C synthetic Fe I lines |
| `make_residual_patterns.py` | `residual_patterns.png` | five residual patterns, including additive background and continuum errors |
| `make_excitation_balance.py` | `excitation_balance.png` | synthetic excitation-balance schematic |
| `make_convolution_area.py` | `convolution_area.png` | synthetic broadening schematic |
| `make_growth_curve.py` | `growth_curve.png` | illustrative Voigt curve of growth |

`style.py` holds the shared palette and Matplotlib settings.
