#!/usr/bin/env python3
"""PIN-MAP.md: which net goes to which Nucleo connector pin, read from the generated netlist (moto-bike)."""
import os
import re
import subprocess
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
KP = os.path.join(HERE, "..")
K = "/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli"
NL = "/tmp/pinmap-netlist.xml"
subprocess.run([K, "sch", "export", "netlist", "--format", "kicadxml", "-o", NL, os.path.join(KP, "moto-bike", "moto-bike.kicad_sch")], capture_output=True)
root = ET.parse(NL).getroot()
rows = {"U103": [], "U309": []}
esp = []
for n in root.find("nets"):
    name = n.get("name").split("/")[-1]
    for x in n.findall("node"):
        if x.get("ref") == "U106" and not name.startswith(("unconnected", "+", "GND")) and "Pad" not in name:
            esp.append((x.get("pin"), (x.get("pinfunction") or "").rsplit("_", 1)[0], name))
        if x.get("ref") in rows and re.match(r"CN\d+-\d+$", x.get("pin")):
            rows[x.get("ref")].append((x.get("pin"), (x.get("pinfunction") or "").rsplit("_", 1)[0], name))

H_NOTES = {
    "PB6": "LPUART1 TX: default VCP is USART3 (SB9/SB18 OFF), but SB8 / SB61 defaults are not printed: measure before FDCAN2_TX",
    "PB7": "LPUART1 RX: same, measure SB34 / SB66 / SB68 before EGT_DRDY",
    "PC8": "SDMMC_D0: SB14 default ON, reaches CN12 (verified)", "PC9": "SDMMC_D1: SB15 default ON, reaches CN12 (verified)", "PF2": "PROVISIONAL (pin plan v0.2): KL15 sense", "PF3": "PROVISIONAL (pin plan v0.2): HOLD", "PF9": "PROVISIONAL: ADXL engine INT1", "PF10": "PROVISIONAL: ADXL swingarm INT1", "PF11": "PROVISIONAL: INA226 alert", "PF15": "PROVISIONAL: C2 IMU INT",
    "PC2": "plan says PC2_C (ADC3 pin behind an analog switch): the morpho pin is PC2, CONFIRM", "PC3": "plan says PC3_C: the morpho pin is PC3, CONFIRM",
    "PA13": "SWD, do not use", "PE7": "PROVISIONAL (pin plan v0.2): UART7_RX for the GSM module, AF7 VERIFY in CubeMX", "PE8": "PROVISIONAL (pin plan v0.2): UART7_TX for the GSM module, AF7 VERIFY in CubeMX", "PE14": "PROVISIONAL (pin plan v0.2): GSM reset", "PE12": "PROVISIONAL (pin plan v0.2): VL53L1X #1 XSHUT", "PE13": "PROVISIONAL (pin plan v0.2): VL53L1X #2 XSHUT", "PD0": "also on CN9 pin 25 (D67)", "PD1": "also on CN9 pin 27 (D66)",
}
G_NOTES = {
    "PC1/PB9": "shares CN7-36 with PB9 through a solder bridge: check SBs", "PC0/PA15": "shares CN7-38 with PA15 through a solder bridge: check SBs",
    "PB8": "BOOT0, never assigned", "PA12": "morpho only (no Arduino header)", "PA11": "morpho only (no Arduino header)",
}
out = ["# Nucleo pin map (generated)", "",
       "Source: the netlist of `moto-bike` (S2 and S4). Connector tables: UM2407 Rev 6 (Nucleo-144, ST morpho CN11/CN12) and UM2505 Rev 7 (Nucleo-64, ST morpho CN7/CN10).",
       "The signals themselves are the pin plan PROPOSALS (`h743-pin-plan.md`, `g474-pin-plan.md` v0.1): this file only adds the connector position.",
       "", "Board power: H743 `+5V` -> CN11-6 (5V_EXT), JP2 on [5-6], 500 mA max. G474 `+5V` -> CN7-6 (E5V), JP5 on [5-6], 500 mA max. VIN is 7-12 V on both: the 14.4 V rail cannot feed it.", ""]
for ref, title, notes in (("U103", "NUCLEO-H743ZI2 (rt-core)", H_NOTES), ("U309", "NUCLEO-G474RE (safety MCU)", G_NOTES)):
    out += ["## " + title, "", "| Net | MCU pin | Connector pin | Check |", "|---|---|---|---|"]
    seen = set()
    for pin, fn, net in sorted(rows[ref], key=lambda r: (r[0].split("-")[0], int(r[0].split("-")[1]))):
        if net in ("GND", "AGND", "+3V3", "+3V3_G", "+5V") or net.startswith("unconnected") or (net, pin) in seen:
            continue
        seen.add((net, pin))
        out.append("| `%s` | %s | %s | %s |" % (net, fn, pin, notes.get(fn, "")))
    out.append("")
out += ["## ESP32-S3 DevKitC-1 (conn node, U106)", "", "| Net | ESP32 pin | DevKit header pin | Check |", "|---|---|---|---|"]
E_NOTES = {"IO1": "PROPOSAL: handlebar PTT input (RTC GPIO, G7 wire group PROPOSAL, not in hardware-integration 3.4)", "IO4": "TWAI TX (hardware-integration)", "IO5": "TWAI RX (hardware-integration)"}
for pin, fn, net in sorted(esp, key=lambda r: (r[0].split("-")[0], int(r[0].split("-")[1]))):
    out.append("| `%s` | %s | %s | %s |" % (net, fn, pin, E_NOTES.get(fn, "")))
out.append("")
open(os.path.join(KP, "PIN-MAP.md"), "w").write("\n".join(out))
print("rows", {k: len(v) for k, v in rows.items()})
