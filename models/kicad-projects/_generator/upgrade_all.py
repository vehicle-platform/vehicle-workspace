#!/usr/bin/env python3
"""Upgrade every generated KiCad file to the installed KiCad's format (avoids the 'older version' prompt)."""
import glob
import os
import subprocess

K = "/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli"
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))


def run(*args):
    subprocess.run([K, *args], capture_output=True, text=True)


def main():
    n = 0
    for f in glob.glob(os.path.join(ROOT, "kicad-projects", "**", "*.kicad_sch"), recursive=True):
        run("sch", "upgrade", "--force", f)
        n += 1
    for f in glob.glob(os.path.join(ROOT, "kicad-projects", "**", "moto-blocks.kicad_sym"), recursive=True):
        run("sym", "upgrade", "--force", f)
        n += 1
    for f in glob.glob(os.path.join(ROOT, "3d-layout", "**", "*.kicad_pcb"), recursive=True):
        run("pcb", "upgrade", "--force", f)
        n += 1
    print("upgraded", n, "files")


if __name__ == "__main__":
    main()
