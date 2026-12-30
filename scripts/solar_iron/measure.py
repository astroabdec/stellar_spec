"""Solve for A(Fe) from the observed finite-window area. See README.md."""
import argparse
import csv
import json
from pathlib import Path

import numpy as np
from scipy.integrate import trapezoid
from scipy.optimize import brentq

from prepare import verify
from synthesis import C, SUN, Engine, broaden

OFF = np.arange(-60, 61)                       # offset, pm
GRID = (615162 + OFF) / 1000                    # nm


def read_flux(path):
    x, y, e = np.loadtxt(path, skiprows=1, unpack=True)
    key = np.floor(1000*x + .5).astype(int) - 615162
    m = np.abs(key) <= 60
    if (not np.array_equal(key[m], OFF) or not np.isfinite(y[m]+e[m]).all()
            or (y[m] <= 0).any() or (e[m] <= 0).any()):
        raise ValueError(f"Check coverage, masks and uncertainties in {path.name}")
    return y[m]


def area(flux, h=30):
    keep = np.abs(OFF) <= h
    return 10000*trapezoid(1-flux[keep], GRID[keep])  # nm -> mA


def two_windows(y):
    a = y[(-50 <= OFF) & (OFF <= -30)].mean()
    b = y[(30 <= OFF) & (OFF <= 50)].mean()
    return y / (a + (b-a) * (OFF + 40) / 80)


def photon_model(highres):
    """Illustrative effective counts on the 1 pm input grid, not a detector model."""
    sigma_pm = 615162 * np.sqrt(42000.**-2 - 115000.**-2) / np.sqrt(8*np.log(2))
    d = OFF[np.abs(OFF) <= 30, None] - OFF[None, :]
    k = np.exp(-.5*(d/sigma_pm)**2)
    k /= k.sum(axis=1, keepdims=True)
    variance = highres / 250**2
    cov = (k*variance) @ k.T
    weights = np.full(61, 10.)
    weights[[0, -1]] *= .5
    sd = np.sqrt(weights @ cov @ weights)
    naive = np.sqrt((weights**2) @ np.diag(cov))
    # The same variance follows by propagating the weights to the input grid.
    np.testing.assert_allclose(sd**2, ((weights @ k)**2) @ variance)
    return sd, naive


def save_table(file, rows):
    with file.open("w", newline="", encoding="utf8") as f:
        writer = csv.writer(f, lineterminator="\n")
        for row in rows:
            writer.writerow([f"{v:.8f}" if isinstance(v, (float, np.floating)) else v for v in row])


def measure(inputs, executable, out):
    verify(inputs)
    engine = Engine(inputs, executable)
    obs = [read_flux(inputs / f"Sun_HARPS_{i}_R42KNorm.txt.gz") for i in range(1, 5)]
    raw = read_flux(inputs / "Sun_HARPS_1_R42K.txt.gz")
    high = read_flux(inputs / "Sun_HARPS_1_RmaxNorm.txt.gz")
    target = area(obs[0])
    out.mkdir(parents=True, exist_ok=True)
    print(f"Input transitions {len(engine.rows)}. Observed area {target:.6f} mA.")

    def synth(a, macro=2., shift=0., **options):
        # Positive shift displaces a model to the red. Used only for a small diagnostic.
        return broaden(engine.spectrum(a, **options), GRID / (1 + shift/C), sigma_macro=macro)

    # These are model results. The observed spectrum is never written to the repository.
    levels = np.round(np.arange(7.10, 7.901, .05), 2)
    grid = np.array([synth(a) for a in levels])
    widths = np.array([area(f) for f in grid])
    if not (np.diff(widths)>0).all() or not widths[0] < target < widths[-1]:
        raise ValueError("Need a monotonic bracket around the measurement.")
    interp = np.interp(target, widths, levels)
    ew_interp = area(synth(interp))

    def solve(w, h=30, **options):
        def error(a):
            return area(synth(a, **options), h) - w
        return brentq(error, 6.95, 8.10, xtol=1.e-6)

    a0 = solve(target)
    base = synth(a0)
    dwdA = (area(synth(a0+.01))-area(synth(a0-.01))) / .02
    slope = (np.log10(area(synth(a0+.01)))-np.log10(area(synth(a0-.01))))/.02
    if abs(area(base)-target) > .001:
        raise ValueError("Re-synthesis missed the required area.")
    m = np.abs(OFF) <= 30
    residual = obs[0] - base
    r0 = np.sqrt(np.mean(residual[m]**2))
    single = synth(a0, mode="single")
    other = synth(a0, mode="others")
    save_table(out/"growth.csv", [["A_Fe", "W20_mA", "W30_mA", "W40_mA", "minimum"]] +
               [[a, area(f, 20), area(f), area(f, 40), f[m].min()] for a, f in zip(levels, grid)])
    save_table(out/"profile.csv", [["air_nm", "all", "target_only", "without_target"]] +
               list(zip(GRID[m], base[m], single[m], other[m])))

    cases = [["case", "obs_mA", "A_Fe", "change_dex", "resynth_mA"]]
    def vary(label, w=target, h=30, **kw):
        a = solve(w, h=h, **kw)
        check = area(synth(a, **kw), h)
        if abs(check-w) > .001:
            raise ValueError(label)
        cases.append([label, w, a, a-a0, check])
        return a

    a_obs = [vary(f"HARPS_{j}", area(f)) for j, f in enumerate(obs, 1)]
    for h in [20, 40]:
        vary(f"half_width_{h}_pm", area(obs[0], h), h=h)
    vary("two_windows", area(two_windows(raw)))
    vary("continuum_up_0.005", area(obs[0]/1.005))
    vary("isolated_fit", mode="single")
    vary("loggf_up_0.10", delta_gf=.1)
    vary("macro_1.5", macro=1.5)
    vary("macro_2.5", macro=2.5)
    vary("model_shift_-0.5", shift=-.5)
    vary("model_shift_+0.5", shift=.5)
    vary("half_step", step=.001)
    vm = vary("micro_0.9", micro=.9)
    vp = vary("micro_1.1", micro=1.1)
    # Keep the microturbulence used in line formation fixed at 1 km/s here.
    # Cross-check sensitivities on two structure grids with the same composition.
    shifts = []
    for k in [2, 0]:
        grid_a = {}
        for t, g in [(5500,45), (5750,45), (6000,45), (5750,40), (5750,50)]:
            model = f"ap00t{t}g{g}k{k}odfnew.dat"
            grid_a[t,g] = vary(f"k{k}_T{t}_g{g/10:.1f}", model=model)
        shifts.append([(grid_a[6000,45]-grid_a[5500,45]) / 500 * 50,
                       (grid_a[5750,50]-grid_a[5750,40]) / 1 * .10])
    save_table(out/"checks.csv", cases)

    # Independent scenario assumptions, except for an explicit T--log g covariance.
    sw, diagonal = photon_model(high)
    s_cont_W = .001*(600-target)
    da = np.array([*shifts[0], (vp-vm)/2])
    corr = np.array([[1.,.5,0.], [.5,1.,0.], [0.,0.,1.]])
    params = np.sqrt(da @ corr @ da)
    budget = np.sqrt(params**2 + (sw/dwdA)**2 + (s_cont_W/dwdA)**2)
    summary = {
        "transitions_in_file": len(engine.rows), "observed_mA": target,
        "linear_A": interp, "linear_resynth_mA": ew_interp, "root_A": a0,
        "root_resynth_mA": area(base), "mA_per_dex": dwdA, "log_slope": slope,
        "target_only_slope": (np.log10(area(synth(a0+.01, mode="single"))) -
                              np.log10(area(synth(a0-.01, mode="single"))))/.02,
        "reference_Wm_mA": area(synth(a0-.01)), "reference_Wp_mA": area(synth(a0+.01)),
        "ten_percent_more_mA": area(synth(a0+np.log10(1.1))),
        "target_only_mA": area(single), "without_target_mA": area(other),
        "residual_rms": r0, "residual_peak_abs": max(abs(residual[m])),
        "residual_blue_mean": residual[m & (OFF<0)].mean(),
        "residual_red_mean": residual[m & (OFF>0)].mean(),
        "core_observed": obs[0][60], "core_model": base[60],
        "four_files_sample_sd_dex": np.std(a_obs, ddof=1),
        "scenario": {
           "shot_mA": sw, "shot_diagonal_only_mA": diagonal, "shot_dex": sw/dwdA,
           "continuum_mA": s_cont_W, "continuum_dex": s_cont_W/dwdA,
           "k0_check_T_dex": shifts[1][0], "k0_check_g_dex": shifts[1][1],
           "T_dex": da[0], "log_g_dex": da[1], "micro_dex": da[2],
           "cross_T_g_dex2": 2*corr[0,1]*da[0]*da[1],
           "atmosphere_dex":params, "combined_dex":budget,
        }
    }
    text = json.dumps(summary, indent=2, allow_nan=False)
    (out/"summary.json").write_bytes((text+"\n").encode("ascii"))
    print(text)
    print("Unique SPECTRUM calls:", len(engine.cache))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, default=Path("build/fe-inputs"))
    parser.add_argument("--spectrum", type=Path, required=True, help="Local SPECTRUM 2.77 executable")
    parser.add_argument("--out", type=Path, default=Path("build/fe-results"))
    args = parser.parse_args()
    measure(args.inputs, args.spectrum, args.out)
