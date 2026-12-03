#!/usr/bin/env python3
"""OPEN-PINS.md (every pin left open, with the reason) and CABLE-LIST.md (every connector pin -> net) from the moto-bike netlist."""
import os
import re
import subprocess
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
KP = os.path.join(HERE, "..")
K = "/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli"
NL = "/tmp/lists-netlist.xml"
subprocess.run([K, "sch", "export", "netlist", "--format", "kicadxml", "-o", NL, os.path.join(KP, "moto-bike", "moto-bike.kicad_sch")], capture_output=True)
root = ET.parse(NL).getroot()
comp = {}
for c in root.find("components"):
    sp = c.find("sheetpath")
    comp[c.get("ref")] = (c.findtext("value") or "", (sp.get("names") if sp is not None else "").strip("/"))
conn = {}      # ref -> [(pin, function, net)]
openp = {}     # ref -> [(pin, function)]
for n in root.find("nets"):
    nm = n.get("name").split("/")[-1]
    for x in n.findall("node"):
        ref = x.get("ref")
        if ref.startswith("#"):
            continue
        fn = x.get("pinfunction") or ""
        if nm.startswith("unconnected"):
            openp.setdefault(ref, []).append((x.get("pin"), fn))
        elif re.match(r"^J\d+$", ref) or ref in ("X1", "SW1", "SW2", "TP1"):
            conn.setdefault(ref, []).append((x.get("pin"), fn, nm))

REASON = {
    "U103": "free pin of the NUCLEO-H743 (pin plan 'free' list or board-reserved: ETH, USB, SWD, VCP, LEDs): not assigned",
    "U309": "free pin of the NUCLEO-G474 (pin plan 'free' list or board-reserved: VCP, SWD, LED, BOOT0): not assigned",
}
MOD_NOTE = {"ALE": "INA226 alert output, not used", "INT1": "ADXL345 interrupt, not used (polled)", "INT2": "ADXL345 interrupt, not used (polled)", "GPIO1": "VL53L1X interrupt, not used",
            "OUT": "AS5600 analog output, I2C is used", "GPO": "AS5600 programmable output, not used", "DIR": "tied to GND on the module", "PPS": "NEO-M8N PPS not wired in Phase 0",
            "RST": "reset line, not used", "NET": "SIM800L antenna status, not used", "L/R": "tied to GND (left channel)"}
out = ["# Open (unconnected) pins - generated", "", "Source: the netlist of `moto-bike`. Every pin below carries a no-connect flag in the schematic; unused Nucleo pins are free for later functions.", ""]
tot = 0
for ref in sorted(openp, key=lambda r: (not r.startswith("U"), r)):
    pins = openp[ref]
    tot += len(pins)
    val, sheet = comp.get(ref, ("", ""))
    if ref in REASON:
        out += ["## %s %s (%s): %d pins" % (ref, val, sheet, len(pins)), "", REASON[ref], "", ", ".join("%s (%s)" % (p, f.rsplit("_", 1)[0] if f else "") for p, f in sorted(pins)), ""]
    else:
        out.append("- **%s** %s (%s): %s" % (ref, val, sheet, "; ".join("%s %s%s" % (p, f.rsplit("_", 1)[0] if "_" in f else f, " - " + MOD_NOTE[f.split("_")[0]] if f.split("_")[0] in MOD_NOTE else "") for p, f in sorted(pins))))
out.insert(4, "Total open pins: %d" % tot)
open(os.path.join(KP, "OPEN-PINS.md"), "w").write("\n".join(out) + "\n")
cl = ["# Connector pin list (generated)", "", "Every connector of the schematics with its pins and nets, i.e. the pin level of the cable schedule on sheet S0 (cable groups G1-G6, P1).", "",
      "| Connector | Sheet | Meaning | Pin | Function | Net |", "|---|---|---|---|---|---|"]
for ref in sorted(conn, key=lambda r: (comp[r][1], int(re.sub(r"\D", "", r) or 0))):
    val, sheet = comp[ref]
    for pin, fn, nm in sorted(conn[ref], key=lambda x: (len(x[0]), x[0])):
        cl.append("| %s | %s | %s | %s | %s | `%s` |" % (ref, sheet, val, pin, fn.rsplit("_", 1)[0], nm))
open(os.path.join(KP, "CABLE-LIST.md"), "w").write("\n".join(cl) + "\n")
print("open pins", tot, "connectors", len(conn))
