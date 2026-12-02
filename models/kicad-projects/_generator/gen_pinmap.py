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
    "PG0": "PROVISIONAL (replaces PB7): CN11-59, Zio CN9-29 D65 I/O (um1974.txt:3046), no SB, EXTI line 0 (no other EXTI input on line 0)",
    "PB6": "MB1137: no VCP / LPUART1 on PB6 (VCP is USART3 PD8/PD9, um1974.txt:1069-1075); Zio QSPI_CS D26 only (um1974.txt:3118): free",
    "PA5": "LD1 sits on PA5 only with SB119 ON / SB120 OFF (um1974.txt:954-955, 1288); the first-listed default is PB0: CONFIRM SB119 is OFF on the board",
    "PA0": "B1 is on PA0 only with SB180 ON / SB173 OFF (um1974.txt:979-980, 1344); default PC13: CONFIRM SB180 OFF. SB179 only routes PA0 to Zio CN10-29",
    "PC8": "SDMMC_D0: SB116 default ON, reaches CN12 (um1974.txt:1282-1284)", "PC9": "SDMMC_D1: SB117 default ON, reaches CN12 (um1974.txt:1282-1284)",
    "PB8": "I2C1_SCL; on Zio A5 only if SB143 ON (um1974.txt:1367); morpho pin is direct", "PB9": "I2C1_SDA; on Zio A4 only if SB138 ON (um1974.txt:1367); morpho pin is direct",
    "PB5": "FDCAN2_RX; on Zio D11 only if SB122 ON (um1974.txt:1300); morpho pin is direct",
    "PF2": "PROVISIONAL (pin plan v0.3): KL15 sense", "PF3": "PROVISIONAL (pin plan v0.3): HOLD", "PF9": "PROVISIONAL: ADXL engine INT1 (EXTI 9)", "PF10": "PROVISIONAL: ADXL swingarm INT1 (EXTI 10); Zio A5 only via SB157 (um1974.txt:1356)", "PF11": "PROVISIONAL: INA226 alert (EXTI 11)", "PF15": "PROVISIONAL: C2 IMU INT (EXTI 15)",
    "PC2": "plan says PC2_C (ADC3 pin behind an analog switch): Table 21 names the morpho pin PC2 (um1974.txt:3215), CONFIRM", "PC3": "plan says PC3_C: the morpho pin is PC3 (um1974.txt:3216), CONFIRM",
    "PA13": "SWD, do not use (um1974.txt:3203-3205, 3252)", "PE7": "PROVISIONAL (pin plan v0.3): UART7_RX for the GSM module, AF7 VERIFY in CubeMX", "PE8": "PROVISIONAL (pin plan v0.3): UART7_TX for the GSM module, AF7 VERIFY in CubeMX", "PE14": "PROVISIONAL (pin plan v0.3): GSM reset", "PE12": "PROVISIONAL (pin plan v0.3): VL53L1X #1 XSHUT", "PE13": "PROVISIONAL (pin plan v0.3): VL53L1X #2 XSHUT", "PD0": "FDCAN1_RX, also on CN9 pin 25 (D67, um1974.txt:3043)", "PD1": "FDCAN1_TX, also on CN9 pin 27 (D66)",
}
G_NOTES = {
    "PC1/PB9": "shares CN7-36 with PB9 through a solder bridge: check SBs", "PC0/PA15": "shares CN7-38 with PA15 through a solder bridge: check SBs",
    "PB8": "BOOT0, never assigned", "PA12": "morpho only (no Arduino header)", "PA11": "morpho only (no Arduino header)",
}
out = ["# Nucleo pin map (generated)", "",
       "Source: the netlist of `moto-bike` (S2 and S4). Connector tables: UM1974 Rev 11 (Nucleo-144, ST morpho CN11/CN12) and UM2505 Rev 7 (Nucleo-64, ST morpho CN7/CN10).",
       "The signals themselves are the pin plan PROPOSALS (`h743-pin-plan.md`, `g474-pin-plan.md` v0.1): this file only adds the connector position.",
       "", "Board power: H743 `+5V` -> CN11-6 (E5V), JP3 on [1-2], 500 mA max. G474 `+5V` -> CN7-6 (E5V), JP5 on [5-6], 500 mA max. VIN is 7-12 V on both: the 14.4 V rail cannot feed it.", ""]
for ref, title, notes in (("U103", "NUCLEO-H743ZI (rt-core)", H_NOTES), ("U309", "NUCLEO-G474RE (safety MCU)", G_NOTES)):
    out += ["## " + title, "", "| Net | MCU pin | Connector pin | Check |", "|---|---|---|---|"]
    seen = set()
    for pin, fn, net in sorted(rows[ref], key=lambda r: (r[0].split("-")[0], int(r[0].split("-")[1]))):
        if net in ("GND", "AGND", "+3V3", "+3V3_G", "+5V") or net.startswith("unconnected") or (net, pin) in seen:
            continue
        seen.add((net, pin))
        out.append("| `%s` | %s | %s | %s |" % (net, fn, pin, notes.get(fn, "")))
    out.append("")
out += ["## MB1137 default-function checks (UM1974 Rev 11)", "",
        "| Pin | Board function on MB1137 | Used here? | Source |", "|---|---|---|---|",
        "| PB7 | LD2 (blue user LED) through SB139 | **was EGT_DRDY, moved to PG0** (PROVISIONAL); alternative: open SB139 | um1974.txt:956, 1292 |",
        "| PB0, PB14 | LD1 green (SB120), LD3 red (SB118) | no | um1974.txt:954-957, 1288-1294 |",
        "| PE1 | free on MB1137 (it is LD2 on the ZI2) | no | um1974.txt:3228 (Table 21 CN11-61) |",
        "| PC13 | B1 USER (SB173) | no | um1974.txt:979 |",
        "| PD8, PD9 | USART3 VCP: SB5/SB6 ON or morpho SB7/SB4 (Table 9 and Table 12 text disagree on the default) | no | um1974.txt:1063-1075 |",
        "| PA9, PA10, PA11, PA12, PG6, PG7, PA8 | USB OTG FS: SB127 / SB125 / SB133 / SB132 / SB187, JP4 | no (PA10 is NOT free while SB125 is ON) | um1974.txt:1121-1160 |",
        "| PA1, PA2, PC1, PC4, PC5, PG11, PG13 | Ethernet RMII (SB13, SB160, SB164, SB178, SB181, SB183, SB182); must not be used on morpho/Zio while ON | no | um1974.txt:1189-1213, 1374-1380 |",
        "| PA7, PB13 | Ethernet RMII_DV / TXD1 only with JP6 / JP7 ON | no | um1974.txt:1192, 1213 |",
        "| PA13, PA14, PB3 | SWD / SWO (SB110) | no | um1974.txt:1258, 3254-3256 |",
        "| PH0, PH1 | HSE: ST-LINK MCO 8 MHz on PH0 by default (SB148 OFF, SB112 + SB149 ON, SB8/SB9 OFF) | no | um1974.txt:1007-1013 |",
        "| PC14, PC15 | LSE crystal X2 (SB144/SB145 OFF by default) | no | um1974.txt:1043-1056, 1311 |",
        "| CN11 / CN12 | male pin headers are **not fitted by default** (OFF): solder them or use Zio | all rows above | um1974.txt:3173 |",
        "", "## ESP32-S3 DevKitC-1 (conn node, U106)", "", "| Net | ESP32 pin | DevKit header pin | Check |", "|---|---|---|---|"]
E_NOTES = {"IO1": "PROPOSAL: handlebar PTT input (RTC GPIO, G7 wire group PROPOSAL, not in hardware-integration 3.4)", "IO4": "TWAI TX (hardware-integration)", "IO5": "TWAI RX (hardware-integration)"}
for pin, fn, net in sorted(esp, key=lambda r: (r[0].split("-")[0], int(r[0].split("-")[1]))):
    out.append("| `%s` | %s | %s | %s |" % (net, fn, pin, E_NOTES.get(fn, "")))
out.append("")
open(os.path.join(KP, "PIN-MAP.md"), "w").write("\n".join(out))
print("rows", {k: len(v) for k, v in rows.items()})
