#!/usr/bin/env python3
"""Standalone design of SCHEMATIC-README section 3: moto-bike-p0 (the Phase 0 ESP32 build). Helmet HUD and HIL bench are not part of the project now."""
import os

from gen_rest import CON, CORE, ANOM, SN, R, C
from helpers import Col
from kicad_sch import Sch, SymLib, uid

HERE = os.path.dirname(os.path.abspath(__file__))
KP = os.path.join(HERE, "..")
KS = "/Applications/KiCad/KiCad.app/Contents/SharedSupport/symbols/"
LIBDIR = os.path.join(HERE, "..", "..", "kicad-lib")
HUD, EH = "moto-hud:", "moto-edge-hil:"
DATE, REV = "2026-12-02", "0.1"
GP, GNDS, P5, P3, P12 = "power:PWR_FLAG", "power:GND", "power:+5V", "power:+3V3", "power:+12V"


def mklib():
    p = {n: KS + n + ".kicad_sym" for n in ("Device", "Connector", "Connector_Generic", "power", "Regulator_Linear", "Switch", "Diode", "74xx", "Isolator")}
    for n in ("moto-core", "moto-anomaly", "moto-safety", "moto-hud", "moto-edge-hil"):
        p[n] = os.path.join(LIBDIR, n + ".kicad_sym")
    return SymLib(p)


def flags(s, nets):
    for k, net in enumerate(nets):
        x, y = round(12.7 + k * 24.13, 2), 30.48
        if net == "GND":
            s.attach((x, y), "down", GNDS, net, 0)
        else:
            s.attach((x, y), "up", P5 if net.startswith("+5") else P3 if net.startswith("+3") else P12, net, 0)
        s.attach((x, y), "right", GP, "", 5.08, flag=True)


def project(name, sheet, title, builder, comments):
    lib = mklib()
    root = uid("root", name)
    s = Sch(lib, name, root, [root, uid("sheet", sheet)], title, REV, DATE, comments, paper="A2")
    builder(s)
    out = os.path.join(KP, name)
    os.makedirs(out, exist_ok=True)
    fn = sheet.lower().replace(" ", "-") + ".kicad_sch"
    open(os.path.join(out, fn), "w").write(s.render())
    r = Sch(lib, name, root, [root], name, REV, DATE, comments)
    r.sheets.append((sheet, fn, 25.4, 55.88, 70.0, 25.4, "2"))
    r.text(name + ": " + title, 25.4, 20.32, 3.0, True)
    open(os.path.join(out, name + ".kicad_sch"), "w").write(r.render())
    open(os.path.join(out, name + ".kicad_pro"), "w").write('{\n  "erc": {"rule_severities": {"lib_symbol_mismatch": "ignore"}},\n  "meta": {"filename": "%s.kicad_pro", "version": 3},\n  "sheets": [],\n  "text_variables": {}\n}\n' % name)
    tbl = "(sym_lib_table\n  (version 7)\n"
    for n in ("moto-core", "moto-anomaly", "moto-safety", "moto-hud", "moto-edge-hil"):
        tbl += '  (lib (name "%s")(type "KiCad")(uri "${KIPRJMOD}/../../kicad-lib/%s.kicad_sym")(options "")(descr ""))\n' % (n, n)
    open(os.path.join(out, "sym-lib-table"), "w").write(tbl + ")\n")
    print("wrote", out)


# ------------------------------------------------------------------ Phase 0 bike (SCHEMATIC-README section 3)
def p0(s):
    s.text("PHASE 0 BIKE  (ESP32-S3 + SN65HVD230 + MPU-6500 + NEO-M8N + power chain + DLC)", 12.7, 10.16, 3.0, True)
    s.text("hardware-integration.md section 1/3. Pins: ESP32 IO4/IO5 TWAI, IO7/IO6 I2C (0x68), IO15/IO16 GPS UART (CONFIRM 7.3), IO8 loop pulse. * = PROPOSAL. Nextion (IO17/IO18) not connected.", 12.7, 17.0, 1.27)
    flags(s, ["+12V_IGN", "+12V_PROT", "+5V", "+3V3_ESP", "GND"])
    a = Col(s, 80, 40, 400, dx=130)
    a.head("POWER CHAIN", "ignition-switched tap; ground straight to the battery negative; sleep current < 1 mA (measure, section 7 T0)")
    a.put(CON(2), "J1", "Harness in", {"1": "+12V_IGN", "2": "GND"})
    a.hpass("Device:Fuse", "F1", "2 A", "+12V_IGN", "~P_F")
    a.hpass("Device:D_Schottky", "D1", "1N5822 (60 V SS36 *)", "~P_F", "~P_RP", pin_l="2", pin_r="1")
    a.vpass("Device:D_TVS", "D2", "SMBJ30CA", "~P_RP", "GND", pin_top="1", pin_bot="2")
    a.hpass("Device:L", "L1", "10 uH 3 A *", "~P_RP", "+12V_PROT")
    a.vpass("Device:C_Polarized", "C1", "470 uF >= 50 V", "+12V_PROT", "GND")
    a.vpass(C, "C2", "100 nF", "+12V_PROT", "GND")
    a.put(CORE + "LM2596HVS-MODULE", "U1", "LM2596HVS (set 5.0 V first)", {"IN-2": "+12V_PROT", "IN-1": "GND", "OUT-2": "+5V", "OUT-1": "GND"},
          desc="LM2596HVS adjustable buck module (4.5-53 V in, 3 A).")
    b = Col(s, 210, 40, 400, dx=130)
    b.head("CONTROLLER", "legacy-telemetry-notes: TWAI TX GPIO4, RX GPIO5")
    b.put(CORE + "ESP32-S3-DEVKITC-1", "U2", "ESP32-S3 DevKitC-1", {"J1-1": "+3V3_ESP", "J1-2": "+3V3_ESP", "J1-4": "TWAI_TX", "J1-5": "TWAI_RX", "J1-6": "I2C_SCL", "J1-7": "I2C_SDA",
                                                                    "J1-8": "UART1_RX", "J1-9": "UART1_TX", "J1-12": "TP_LOOP", "J1-21": "+5V", "J1-22": "GND"})
    b.put(CORE + "ESP32-S3-DEVKITC-1", "U2", "ESP32-S3 DevKitC-1", {"J3-1": "GND", "J3-21": "GND", "J3-22": "GND"}, unit=2)
    b.put(CON(1), "TP1", "loop() pulse test point (scope)", {"1": "TP_LOOP"})
    c = Col(s, 340, 40, 400, dx=130)
    c.head("CAN + SENSORS")
    c.put(SN, "U3", "SN65HVD230", {"J1-1": "+3V3_ESP", "J1-2": "GND", "J1-3": "TWAI_TX", "J1-4": "TWAI_RX", "J2-1": "CAN_H", "J2-2": "CAN_L"},
          note="remove the on-board 120 ohm if present (CONFIRM)")
    c.put(CORE + "OBD2-J1962", "X1", "DLC Y-cable (< 50 cm, twisted)", {"ROW1-4": "GND", "ROW1-5": "GND", "ROW1-6": "CAN_H", "ROW2-6": "CAN_L"}, note="DLC 4/6-pin side CONFIRM")
    c.put(CORE + "MPU6500-MODULE", "M1", "MPU-6500 (I2C 0x68)", {"J1-1": "+3V3_ESP", "J1-2": "GND", "J1-3": "I2C_SCL", "J1-4": "I2C_SDA", "J1-7": "GND"})
    c.put(CORE + "NEO-M8N-GPS-MODULE", "M2", "NEO-M8N", {"J1-1": "+3V3_ESP", "J1-2": "GND", "J1-3": "UART1_RX", "J1-4": "UART1_TX"}, note="module TX -> IO15; UART 3.3 V; PPS not connected in Phase 0")
    s.finalize_nets(skip=set(s.pending))      # Phase 0 sheet: labels only (its netlist is not covered by verify_routes.py)


if __name__ == "__main__":
    project("moto-bike-p0", "P0 Phase0", "Phase 0 bike", p0, ["ESP32-S3 telemetry build; SCHEMATIC-README section 3", "* = PROPOSAL; CONFIRM items on the sheet"])
    import upgrade_all

    upgrade_all.main()
