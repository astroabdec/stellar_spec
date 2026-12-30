"""Independent, offline arithmetic checks of the published or regenerated tables."""
import argparse
import csv
import json
from math import isclose, log10, sqrt
from pathlib import Path
from statistics import stdev


def close(x, y, atol=1e-5):
    if not isclose(x, y, abs_tol=atol, rel_tol=0):
        raise ValueError(f"{x} != {y} within {atol}")


def rows(src):
    with src.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check(folder):
    growth = rows(folder / "growth.csv")
    profiles = rows(folder / "profile.csv")
    checks = rows(folder / "checks.csv")
    metrics = json.loads((folder / "summary.json").read_text(encoding="utf-8"))
    scenario = metrics["scenario"]
    measured = metrics["observed_mA"]
    close(measured, 48.067258)
    close(len(growth), 17)
    close(len(profiles), 61)
    close(len(checks), 27)
    close(len({row["case"] for row in checks}), 27)
    points = [(float(p["A_Fe"]), float(p["W30_mA"])) for p in growth]
    for n, (a, w) in enumerate(points):
        close(a, 7.10+.05*n)
        if n and w <= points[n-1][1]:
            raise ValueError("Grid must increase.")
    [(lo, hi)] = [(low, high) for low, high in zip(points, points[1:])
                  if low[1] <= measured < high[1]]
    guess = lo[0]+(hi[0]-lo[0])*(measured-lo[1])/(hi[1]-lo[1])
    close(guess, metrics["linear_A"])
    close(guess, metrics["root_A"], .0001)
    close(metrics["linear_resynth_mA"], measured, .001)
    close(100*(metrics["ten_percent_more_mA"]/measured-1), 4.44, .02)
    for i, row in enumerate(profiles):
        close(float(row["air_nm"]), (615132+i)/1000)
    for column, key in [("all", "root_resynth_mA"), ("target_only", "target_only_mA"),
                        ("without_target", "without_target_mA")]:
        depths = [1-float(row[column]) for row in profiles]
        w = 10*(sum(depths)-(depths[0]+depths[-1])/2)
        close(w, metrics[key])
    for row in checks:
        close(float(row["resynth_mA"]), float(row["obs_mA"]), .001)
        close(float(row["A_Fe"])-metrics["root_A"], float(row["change_dex"]))
    a = {row["case"]: float(row["A_Fe"]) for row in checks}
    close(a["HARPS_1"], metrics["root_A"])
    close(stdev(a[f"HARPS_{i}"] for i in range(1, 5)), metrics["four_files_sample_sd_dex"])
    wm, wp = metrics["reference_Wm_mA"], metrics["reference_Wp_mA"]
    close(log10(wp/wm)/.02, metrics["log_slope"])
    dw = (wp-wm)/.02
    close(dw, metrics["mA_per_dex"])
    for grid, tag in [("k2", ""), ("k0", "k0_check_")]:
        t = (a[grid+"_T6000_g4.5"]-a[grid+"_T5500_g4.5"])*.1
        g = (a[grid+"_T5750_g5.0"]-a[grid+"_T5750_g4.0"])*.1
        close(t, scenario[tag+"T_dex"])
        close(g, scenario[tag+"g_dex" if tag else "log_g_dex"])
    t, g = scenario["T_dex"], scenario["log_g_dex"]
    v = (a["micro_1.1"]-a["micro_0.9"])/2
    close(v, scenario["micro_dex"])
    cross = 2*.5*t*g
    close(cross, scenario["cross_T_g_dex2"], 1e-9)
    param_var = t*t+g*g+v*v+cross
    close(sqrt(param_var), scenario["atmosphere_dex"])
    c = .001*(600-measured)
    close(c, scenario["continuum_mA"])
    combined = sqrt(param_var+(scenario["shot_mA"]**2+c*c)/dw**2)
    close(combined, scenario["combined_dex"])
    print(f"Grid interpolation {guess:.6f}, re-synthesis {metrics['root_resynth_mA']:.6f} mA")
    print(f"Local log slope {log10(wp/wm)/.02:.4f}, example uncertainty {combined:.4f} dex")
    return points, a


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, nargs="?")
    args = parser.parse_args()
    p0, a0 = check(Path(__file__).resolve().parent/"example")
    if args.folder:
        p1, a1 = check(args.folder)
        for (_, w0), (_, w1) in zip(p0, p1):
            close(w0, w1, .01)
        for key in a0:
            close(a0[key], a1[key], .001)
    print("OK")
