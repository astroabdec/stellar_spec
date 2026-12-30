"""Optional Windows build of SPECTRUM from an existing iSpec v2023.08.04 source tree."""
import argparse
from pathlib import Path
import re
import subprocess


def build(source, zig, output):
    source = source.resolve(strict=True)
    compiler = zig.resolve(strict=True)
    output = output.resolve()
    if output.exists():
        raise FileExistsError(f"Choose a new output file: {output}")
    makefile = (source / "Makefile").read_text(encoding="ascii")
    dependencies = makefile.split("spectrum:", 1)[1].split("abund2.o:", 1)[0]
    files = [name + ".c" for name in re.findall(r"(\w+)\.o", dependencies)]
    if len(files) != 81 or "spectrum.c" not in files:
        raise ValueError("Use the SPECTRUM folder from iSpec v2023.08.04.")
    output.parent.mkdir(parents=True, exist_ok=True)
    flags = ["-std=gnu89", "-fcommon", "-Wno-implicit-function-declaration",
             "-Wno-deprecated-non-prototype", "-Wno-return-type",
             "-Wno-incompatible-pointer-types", "-Wno-unused-value",
             "-Wno-dangling-else", "-O2", "-o", str(output)]
    subprocess.run([str(compiler), "cc", *flags, *files, "-lm"], cwd=source, check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Path to synthesizer/spectrum")
    parser.add_argument("--zig", required=True, type=Path, help="Path to zig.exe (0.13.0)")
    parser.add_argument("--out", default=Path("build/spectrum.exe"), type=Path)
    args = parser.parse_args()
    build(args.source, args.zig, args.out)
