#!/usr/bin/env python3
"""Generate with and without routed wires and compare the netlists; nets that change are put on route_skip.json."""
import json
import os
import subprocess
import sys
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
KP = os.path.join(HERE, "..")
K = "/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli"
SK = os.path.join(HERE, "route_skip.json")


def gen(no_route):
    env = dict(os.environ)
    env.pop("NO_ROUTE", None)
    if no_route:
        env["NO_ROUTE"] = "1"
    subprocess.run([sys.executable, os.path.join(HERE, "gen_all.py")], env=env, capture_output=True, check=True)


def nets():
    out = "/tmp/vr.xml"
    subprocess.run([K, "sch", "export", "netlist", "--format", "kicadxml", "-o", out, os.path.join(KP, "moto-bike", "moto-bike.kicad_sch")], capture_output=True)
    root = ET.parse(out).getroot()
    part, name_of = set(), {}
    for n in root.find("nets"):
        nodes = frozenset((x.get("ref"), x.get("pin")) for x in n.findall("node") if not x.get("ref").startswith("#"))
        if len(nodes) < 2:
            continue
        nm = n.get("name").split("/")[-1]
        part.add(nodes)
        for nd in nodes:
            name_of[nd] = nm
    return part, name_of


if os.path.exists(SK):
    os.remove(SK)
gen(True)
base, base_name = nets()
skip = set()
for it in range(4):
    json.dump(sorted(skip), open(SK, "w"))
    gen(False)
    after, _ = nets()
    bad = after - base
    lost = base - after
    print("pass", it, "routed-only nets differing:", len(bad), "lost:", len(lost), "skipped:", len(skip))
    if not bad and not lost:
        break
    for s in list(bad) + list(lost):
        for nd in s:
            skip.add(base_name.get(nd, ""))
    skip.discard("")
print("final skip list:", len(skip))
