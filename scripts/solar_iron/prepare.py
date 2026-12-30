"""Obtain the public inputs for the 615.162 nm exercise, outside version control."""
import argparse
from contextlib import closing
import hashlib
from pathlib import Path
import tarfile
from urllib.request import urlopen

ATLAS = "https://wwwuser.oats.inaf.it/fiorella.castelli/"
LIB = "https://www.blancocuaresma.com/s/repository/gaia_benchmark_stars_library/2025/all/"
RELEASE = "https://github.com/marblestation/iSpec/releases/download/v2023.08.04/input.tar.gz"
SHA = {
    "ap00t5777g44377k1odfnew.dat": "118134eb679f6c45de97f3ec7f5a55cc8a0999fef244efb94b122a5ed5e1af3a",
    "ap00t5500g45k2odfnew.dat": "ef4253cadf301c8458b4724240f0f0506d0888b68905685fc51607cd5226afe0",
    "ap00t5750g40k2odfnew.dat": "862df11e5aa72a571d9e776abf2c9445d2b7f515d72a80b215904df039715bba",
    "ap00t5750g45k2odfnew.dat": "1f49874e3219f4d879aadf256689b864e0b90385a856d3968868e22e0df5966e",
    "ap00t5750g50k2odfnew.dat": "f8498eca2b0af971cf0744a145865eec3cc470f2722c34d595e127a89951ebc6",
    "ap00t6000g45k2odfnew.dat": "f56cdcf552fc272eec94bdf52c780f7718a9832564476f6e622f671066310d99",
    "ap00t5500g45k0odfnew.dat": "d413cb9e84a109df1ef698ceee93617a410ae561df1adaf9863b84e274839724",
    "ap00t5750g40k0odfnew.dat": "6502689b1c7395c77c1090d8258acd572130d1a1ac1d1a3ac9a66687cd22ea43",
    "ap00t5750g45k0odfnew.dat": "4673074e9e02fbaccb5c57e559e26fe52a153f0a304b8feb8695d7d105593ec7",
    "ap00t5750g50k0odfnew.dat": "bf062d92a1d40200f5e0e3c704beeb7778f62749e6b970a745e1f6a2dac8ebcd",
    "ap00t6000g45k0odfnew.dat": "4a73c4ef827766fd76fd1413c3fb5930702bc49ade4ad2784a912ba5a051bd9f",
    "Sun_HARPS_1_R42K.txt.gz": "c42215dad0a67d999442bcdae9f1e1076c83d55fd7f0169c753ea595361b18ce",
    "Sun_HARPS_1_R42KNorm.txt.gz": "b39dd37ddc71f4f1cda797d2be4043e42c022fa4cd94659c9d926091cb2e9f63",
    "Sun_HARPS_2_R42KNorm.txt.gz": "b9b7823c3b763c5eeade8afc8e094c13bbe53b63e6c29c6510b813a5ba776a05",
    "Sun_HARPS_3_R42KNorm.txt.gz": "bc4b49eb8ba4cf335857bee27b3c921e6ccd97b25d20462adb7d5cc53fc45a39",
    "Sun_HARPS_4_R42KNorm.txt.gz": "212b5c137fbd541b05391ddb26ef0065b8da4f21cc1d32c7d3b43a69ab79258a",
    "Sun_HARPS_1_RmaxNorm.txt.gz": "cd3206f006af282af00b3fc495b2035bff24282a8ed10d52271cd13e45b4737d",
    "input/abundances/Grevesse.1998/stdatom.dat":
        "5538c46b15ef8128bf01cab89e12e7bc4f51080090457fededdc5e7255f1ee12",
    "input/linelists/transitions/GESv6_atom_nohfs_noiso.420_920nm/atomic_lines.tsv":
        "480dc8e1b64a05d955d57b9a6b6bd21fe61d6de768e000d7a50b45deee4e57f3",
}


def check(name, data):
    if hashlib.sha256(data).hexdigest() != SHA[name]:
        raise ValueError(f"Different bytes for {name}. Check the version before proceeding.")


def verify(folder):
    for name in SHA:
        check(name, (folder / name).read_bytes())
    # Equal [M/H] can still hide different element mixtures.
    def mixture(name):
        rows = (folder / name).read_text("ascii").splitlines()
        return [row.split() for row in rows if "ABUNDANCE CHANGE" in row]
    solar = mixture("ap00t5777g44377k1odfnew.dat")
    if not solar or any(mixture(n) != solar for n in SHA if n.endswith("odfnew.dat")):
        raise ValueError("ATLAS9 composition differs from the solar model.")


def save(folder, name, data):
    check(name, data)
    path = folder / name
    path.parent.mkdir(exist_ok=True, parents=True)
    with path.open("xb") as dst:
        dst.write(data)


def prepare(folder, archive=None):
    need = set()
    for name in SHA:
        path = folder / name
        if path.exists():
            check(name, path.read_bytes())
        elif name.startswith("input/"):
            need.add(name)
        else:
            if name.startswith("Sun_"):
                base = LIB
            else:
                grid = "gridp00k2odfnew" if "k2odfnew" in name else "gridp00k0odfnew"
                base = ATLAS + ("sun/" if "5777" in name else f"grids/{grid}/")
            print("Reading", base + name, flush=True)
            with urlopen(base + name, timeout=90) as r:
                save(folder, name, r.read(16*1024*1024))
    if need:
        print("Reading iSpec input.tar.gz; stopping after both required files.", flush=True)
        stream = archive.open("rb") if archive else urlopen(RELEASE, timeout=120)
        with closing(stream), tarfile.open(fileobj=stream, mode="r|gz", bufsize=1024*1024) as tar:
            for item in tar:
                if item.name not in need or not item.isfile():
                    continue
                if item.size > 32*1024*1024:
                    raise ValueError("Unexpected file size")
                save(folder, item.name, tar.extractfile(item).read())
                need.remove(item.name)
                if not need:
                    break
        if need:
            raise ValueError(f"Missing iSpec input files: {sorted(need)}")
    verify(folder)
    print(f"All {len(SHA)} inputs match the reference.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, default=Path("build/fe-inputs"))
    parser.add_argument("--archive", type=Path, help="Optional local iSpec input.tar.gz")
    args = parser.parse_args()
    prepare(args.inputs, args.archive)
