"""Run SPECTRUM 2.77 (iSpec v2023.08.04 source) in an isolated directory."""
import csv
from pathlib import Path
import shutil
import subprocess
import tempfile

import numpy as np
from scipy.special import ndtr

C = 299792.458  # km/s
LINE = 6151.617  # GESv6 air wavelength in angstroms
SUN = "ap00t5777g44377k1odfnew.dat"
ATOM = "input/abundances/Grevesse.1998/stdatom.dat"
GES = "input/linelists/transitions/GESv6_atom_nohfs_noiso.420_920nm/atomic_lines.tsv"


def line_list(path):
    """Read one atomic list only. No isotope column in the CLI without switch i."""
    with path.open(encoding="utf-8", newline="") as src:
        rows = [r for r in csv.DictReader(src, delimiter="\t")
                if 6129 <= float(r["wave_A"]) <= 6174 and r["spectrum_support"] == "T"]
    rows.sort(key=lambda r: float(r["wave_A"]))
    if sum(is_target(r) for r in rows) != 1:
        raise ValueError("Expected one target in GESv6.")
    return rows


def is_target(r):
    return float(r["wave_A"]) == LINE and r["element"].strip() == "Fe 1"


def as_spectrum(rows, mode="all", delta_gf=0.0):
    lines = []
    if mode not in {"all", "single", "others"}:
        raise ValueError(mode)
    for r in rows:
        target = is_target(r)
        if (mode == "single" and not target) or (mode == "others" and target):
            continue
        kind = r["spectrum_transition_type"]
        if (kind not in ("99", "GA", "AO") or r["molecule"] != "F"
                or int(r["spectrum_synthe_isotope"]) != 0):
            raise ValueError("Unexpected transition in the selected input.")
        gf = float(r["loggf"]) + (delta_gf if target else 0)
        values = [r["wave_A"], r["spectrum_moog_species"], r["lower_state_cm1"],
                  r["upper_state_cm1"], f"{gf:.5f}", r["spectrum_fudge_factor"], kind,
                  r["rad"], r["stark"], r["waals"], "_".join(r["element"].split())]
        line = " ".join(values)
        if len(line) >= 98:
            raise ValueError("Line exceeds SPECTRUM input buffer.")
        lines.append(line)
    return "\n".join(lines) + "\n"


class Engine:
    def __init__(self, inputs, executable):
        self.inputs = Path(inputs).resolve()
        self.executable = Path(executable).resolve(strict=True)
        self.rows = line_list(self.inputs / GES)
        self.cache = {}

    def spectrum(self, abundance, model=SUN, micro=1., mode="all", delta_gf=0., step=.002):
        key = (round(abundance, 7), model, micro, mode, delta_gf, step)
        if key in self.cache:
            return self.cache[key]
        with tempfile.TemporaryDirectory(prefix="fe615-") as tmp:
            p = Path(tmp)
            shutil.copyfile(self.inputs / model, p / "sun.mod")
            shutil.copyfile(self.inputs / ATOM, p / "stdatom.dat")
            (p / "line.lst").write_bytes(as_spectrum(self.rows, mode, delta_gf).encode("ascii"))
            (p / "fixed.dat").write_bytes(f"HYDROGEN\n26 {abundance:.7f}\n".encode("ascii"))
            # t: ATLAS9 header. x: fixed element. n: suppress per-sample output.
            control = f"sun.mod\nline.lst\nfixed.dat\nresult.dat\n{micro}\n6149,6154\n{step}\n"
            proc = subprocess.run([str(self.executable), "txn"], cwd=p, input=control.encode("ascii"),
                                  capture_output=True, timeout=90)
            log = (proc.stdout + proc.stderr).decode(errors="replace")
            if (proc.returncode or "Version 2.77" not in log or "Integrated Disk" not in log
                    or any(s in log.lower() for s in ("warning", "error", "cannot", "not support"))):
                raise RuntimeError(log[:1000])
            angstrom, flux = np.loadtxt(p / "result.dat").T
        if (not np.isfinite(flux).all() or min(flux) <= 0 or
                not np.allclose(np.diff(angstrom), step, atol=1e-7, rtol=0)
                or angstrom[0] > 6149.1 or angstrom[-1] < 6153.9):
            raise ValueError("Unexpected SPECTRUM sampling or intensity.")
        self.cache[key] = angstrom / 10, flux
        return self.cache[key]


def broaden(spectrum, grid, sigma_macro=2., vsini=1.9, eps=.6, resolution=42000.):
    """Use a local constant velocity spacing and a linear limb-darkening law."""
    x, y = spectrum
    dv = C * (x[1]-x[0]) / (LINE / 10)
    sigma = np.hypot(C / resolution / np.sqrt(8*np.log(2)), sigma_macro)
    v = np.arange(-np.ceil(6*sigma/dv), np.ceil(6*sigma/dv)+1) * dv
    instrumental = ndtr((v+dv/2)/sigma) - ndtr((v-dv/2)/sigma)
    # Bin-integrated rotation kernel: primitive of the two terms in rotation.md.
    def primitive(t):
        u = np.clip(t / vsini, -1, 1)
        return ((1-eps)*(u*np.sqrt(1-u*u)+np.arcsin(u)) + np.pi*eps/2*(u-u**3/3))
    rotation = (primitive(v+dv/2)-primitive(v-dv/2)) if vsini else np.array([1.])
    k = np.convolve(instrumental / instrumental.sum(), rotation / rotation.sum())
    radius = len(k)//2
    if grid[0] < x[radius] or grid[-1] > x[-radius-1]:
        raise ValueError("Insufficient padding around line.")
    return np.interp(grid, x[radius:-radius], np.convolve(y, k, mode="valid"))
