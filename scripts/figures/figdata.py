"""Data helpers shared by the local figure scripts.

The benchmark spectra are downloaded on demand into a local cache and
are not redistributed with the repository.
"""

import gzip
import urllib.request

import numpy as np

from style import DATA_CACHE

BENCHMARK_URLS = {
    "Sun_HARPS_1_R42KNorm.txt.gz": (
        "https://www.blancocuaresma.com/s/repository/gaia_benchmark_stars_library/2025/all/"
        "Sun_HARPS_1_R42KNorm.txt.gz"
    ),
    "Sun_HARPS_1_R42K.txt.gz": (
        "https://www.blancocuaresma.com/s/repository/gaia_benchmark_stars_library/2025/all/"
        "Sun_HARPS_1_R42K.txt.gz"
    ),
    "Sun_HARPS_1_RmaxNorm.txt.gz": (
        "https://www.blancocuaresma.com/s/repository/gaia_benchmark_stars_library/2025/all/"
        "Sun_HARPS_1_RmaxNorm.txt.gz"
    ),
    "Sun_NARVAL_1_R42KNorm.txt.gz": (
        "https://www.blancocuaresma.com/s/repository/gaia_benchmark_stars_library/2025/all/"
        "Sun_NARVAL_1_R42KNorm.txt.gz"
    ),
    "Sun_synthetic_turbospectrum_R42KNorm.txt.gz": (
        "https://www.blancocuaresma.com/s/repository/gaia_benchmark_stars_library/2025/all/"
        "Sun_synthetic_turbospectrum_R42KNorm.txt.gz"
    ),
}


def ensure_benchmark(gz_name):
    path = DATA_CACHE / gz_name
    if not path.is_file():
        if gz_name not in BENCHMARK_URLS:
            raise KeyError(f"No source URL recorded for {gz_name}")
        DATA_CACHE.mkdir(parents=True, exist_ok=True)
        print(f"Downloading {gz_name} to {path}")
        urllib.request.urlretrieve(BENCHMARK_URLS[gz_name], path)
    return path


def load_benchmark(gz_name):
    path = ensure_benchmark(gz_name)
    with gzip.open(path, "rt") as handle:
        header = handle.readline().strip().split()
    data = np.loadtxt(path, skiprows=1)
    return {name: data[:, i] for i, name in enumerate(header)}


load_harps = load_benchmark


def milli(wave):
    """Round wavelengths to the 0.001 nm grid used in the exercises."""
    return np.floor(wave * 1000 + 0.5).astype(int)


def select_rounded(wave, wave_min, wave_max):
    key = milli(wave)
    lo = int(round(wave_min * 1000))
    hi = int(round(wave_max * 1000))
    return (key >= lo) & (key <= hi)
