#!/usr/bin/env python3
"""Generate the `moto-bike` KiCad project, sheet S1 (Board A power section).

    python3 models/kicad-projects/_generator/gen_moto_bike.py [output dir]

Source of truth for the content: vehicle-defs/docs/hardware-integration.md §3.2/§3.4 and
models/kicad-lib/SCHEMATIC-README.md §2 and §4 (S1). Values marked PROPOSAL are starting values
only (the SCHEMATIC-README rule: CONFIRM/TBD items are never drawn on a guess).

After the first manual edit in KiCad the .kicad_sch files are the source of truth; do not
regenerate over hand edits.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kicad_sch import Sch, SymLib, uid  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "moto-bike")
PROJECT = os.environ.get("PROJECT", "moto-bike")
ONLY = os.environ.get("ONLY", "")   # e.g. "S1 Power" for a standalone board project
LIBDIR = os.path.join(HERE, "..", "..", "kicad-lib")
KS = "/Applications/KiCad/KiCad.app/Contents/SharedSupport/symbols/"

REL = os.environ.get("REL", "../../kicad-lib")
lib = SymLib({
    "Device": KS + "Device.kicad_sym", "Connector": KS + "Connector.kicad_sym",
    "Connector_Generic": KS + "Connector_Generic.kicad_sym", "power": KS + "power.kicad_sym",
    "Regulator_Linear": KS + "Regulator_Linear.kicad_sym",
    "moto-core": os.path.join(LIBDIR, "moto-core.kicad_sym"),
})

ROOT = uid("root", PROJECT)
SHEET = uid("sheet", "S1 Power")
DATE = "2026-12-02"
REV = "0.1"

s = Sch(lib, PROJECT, ROOT, [ROOT, SHEET], "moto-bike S1 - Power (Board A)", REV, DATE, [
    "Board A power section (D-082). Sources: hardware-integration 3.2, SCHEMATIC-README S1",
    "* = PROPOSAL value; CONFIRM items are in the notes",
    "Generated; hand edits become the source of truth",
], paper="A2")

GND, GNDA, P5, P12 = "power:GND", "power:GNDA", "power:+5V", "power:+12V"
H = 3.81  # half body length of two-pin passives
P12PTS, P5PTS, AGNDPTS = [], [], []   # power-symbol points that get real wires (finalize_nets, kind "p")


from kicad_sch import Inst  # noqa: E402


def _place(libid, ref, value, x, y, anchor, accept, **kw):
    """Try the four rotations; keep the one where `anchor` lands on (x, y) and accept(inst) holds."""
    x, y = round(x, 2), round(y, 2)
    for rot in (0, 90, 180, 270):
        probe = Inst(s, libid, ref, value, 0, 0, rot)
        ax, ay = probe.pin(anchor)
        ox, oy = round(x - ax, 2), round(y - ay, 2)
        cand = Inst(s, libid, ref, value, ox, oy, rot)
        if accept(cand):
            return s.add(libid, ref, value, ox, oy, rot, **kw)
    raise RuntimeError("no orientation for " + ref)


def series(libid, ref, value, x_in, y, pin_in="1", pin_out="2", **kw):
    """Horizontal two-pin part: pin_in on the left at (x_in, y), pin_out to its right."""
    return _place(libid, ref, value, x_in, y, pin_in,
                  lambda c: abs(c.pin(pin_out)[1] - y) < 0.01 and c.pin(pin_out)[0] > x_in, **kw)


def shunt(libid, ref, value, x, y_top, pin_top="1", pin_bot="2", **kw):
    """Vertical two-pin part: pin_top at (x, y_top), pin_bot straight below it."""
    return _place(libid, ref, value, x, y_top, pin_top,
                  lambda c: abs(c.pin(pin_bot)[0] - x) < 0.01 and c.pin(pin_bot)[1] > y_top, **kw)


def attach2(pt, d1, l1, d2, libid, value, l2=0.0):
    """Stub of l1 in direction d1, then l2 in direction d2, then a power symbol pointing d2."""
    v = dict(up=(0, -1), down=(0, 1), left=(-1, 0), right=(1, 0))
    mid = (round(pt[0] + v[d1][0] * l1, 2), round(pt[1] + v[d1][1] * l1, 2))
    s.wire(pt, mid)
    return s.attach(mid, d2, libid, value, l2)


def tflag(pt, direction="right", length=5.08):
    """PWR_FLAG on a short spur off an existing net point."""
    return s.attach(pt, direction, "power:PWR_FLAG", "PWR_FLAG", length, flag=True)


def rail(y, *xs):
    xs = sorted(xs)
    for a, b in zip(xs, xs[1:]):
        s.wire((a, y), (b, y))


# ====================================================================== layout constants
Y0 = 78.74    # input chain / buck row
Y1 = 154.94   # branch fuses row
Y2 = 198.12   # divider / AGND / LDO row


def head(txt, x, y, sub=None):
    s.text(txt, x, y, 2.0, True)
    if sub:
        s.text(sub, x, y + 4.5, 1.0)


# ---------------------------------------------------------------------- section titles
s.text("S1  POWER - BOARD A  (7 x 7 cm perfboard)", 12.7, 10.16, 3.0, True)
s.text("rev %s  %s   Phase 0 bring-up version (gate B1): ignition-switched 12 V in. The D-138 KL30 high-side switch + HOLD latch is NOT drawn yet.  "
       "* = PROPOSAL value." % (REV, DATE), 12.7, 17.0, 1.27)
head("1  INPUT PROTECTION", 12.7, 45.72, "hardware-integration.md 3.2: fuse > reverse polarity > TVS > LC > protected 12 V")
head("2  5 V BUCK + CURRENT MONITOR", 172.72, 45.72, "SCHEMATIC-README S1")
head("3  5 V OUTPUTS", 312.42, 45.72)
head("4  FUSED BRANCHES FROM +12V_PROT", 12.7, 124.46, "C1-IO and C2 separate (D-082 item 2); Pi 5 own fuse (P1)")
head("5  BATTERY SENSE + AGND", 12.7, 170.18)
head("6  OFF-BOX SENSOR 3.3 V RAIL  (option (b) *)", 152.4, 170.18)

# ====================================================================== 1. input chain
J1 = s.add("Connector:Screw_Terminal_01x02", "J1", "Harness in (G1)", 33.02, Y0 + 2.54, 180,
           ref_at=(33.02, Y0 - 5.5), val_at=(33.02, Y0 + 9.0),
           extra={"Description": "G1: +12V_IGN (pin 2) and GND (pin 1) to the battery negative, 22 AWG twisted"})
hot, gnd_in = J1.pin(2), J1.pin(1)          # pin 2 = +12V_IGN on the rail, pin 1 = GND below it
tflag(s.attach(gnd_in, "down", GND, "GND", 2.54), "right")

F1 = series("Device:Fuse", "F1", "2 A", 53.34, Y0)
D1 = series("Device:D_Schottky", "D1", "1N5822 *", 78.74, Y0, pin_in="2", pin_out="1")
D2 = shunt("Device:D_TVS", "D2", "SM8S30A * (6.6 kW load-dump clamp)", 96.52, Y0,
           desc="PROPOSAL: SM8S30A class 6.6 kW (10/1000 us) automotive TVS, unidirectional; replaces SMBJ30CA (600 W)")
L1 = series("Device:L", "L1", "10 uH 3 A *", 116.84, Y0)
C1 = shunt("Device:C_Polarized", "C1", "470 uF 63 V", 137.16, Y0)
C2 = shunt("Device:C", "C2", "100 nF", 154.94, Y0)

s.wire(hot, (43.18, Y0), F1.pin(1))
s.wire(F1.pin(2), D1.pin(2))
s.wire(D1.pin(1), (96.52, Y0), L1.pin(1))
s.wire(L1.pin(2), (137.16, Y0), (154.94, Y0), (160.02, Y0), (165.1, Y0))
for part in (D2, C1, C2):
    s.attach(part.pin(2), "down", GND, "GND")
s.label("+12V_IGN", 39.5, Y0)
s.label("12V_FUSED", 62.5, Y0)
s.label("12V_RP", 99.06, Y0)
P12PTS.append(s.attach((165.1, Y0), "up", P12, "+12V_PROT"))
s.attach((160.02, Y0), "up", "power:PWR_FLAG", "PWR_FLAG", 0, flag=True)
s.attach((43.18, Y0), "up", "power:PWR_FLAG", "PWR_FLAG", 0, flag=True)

# ====================================================================== 2. buck + INA226
U1 = s.add("moto-core:LM2596HVS-MODULE", "U1", "LM2596HVS", 190.5, Y0 + 1.27, 0,
           desc="LM2596HVS adjustable buck module (4.5-53 V in, 3 A).", ref_at=(190.5, Y0 - 8.0), val_at=(190.5, Y0 + 8.0))
inp, inm = U1.pin("IN-2"), U1.pin("IN-1")
outp, outm = U1.pin("OUT-2"), U1.pin("OUT-1")
P12PTS.append(s.attach(inp, "left", P12, "+12V_PROT", 7.62))
s.attach(inm, "up", GND, "GND", 5.08)
s.attach(outm, "up", GND, "GND", 5.08)

U2 = s.add("moto-core:INA226-MODULE", "U2", "INA226 #1 (0x40)", 254.0, Y0 + 1.27, 0, mirror="y",
           desc="INA226 I2C current/power monitor module (CJMCU-226, 0.1 ohm shunt).",
           ref_at=(254.0, Y0 - 9.5), val_at=(254.0, Y0 + 16.0))
s.wire(outp, U2.pin("J2-1"))
s.label("+5V_BUCK", 217.0, Y0 + 1.27)
# VBS and IN- on the +5V side of the shunt; VCC on the right
vbs, inn = U2.pin("J1-6"), U2.pin("J2-2")
P5PTS.append(attach2(vbs, "left", 2.54, "up", P5, "+5V", 2.54))
P5PTS.append(attach2(inn, "left", 5.08, "down", P5, "+5V", 2.54))
_p5 = attach2(U2.pin("J1-1"), "right", 2.54, "up", P5, "+5V", 2.54)
P5PTS.append(_p5)
tflag(_p5, "right")
s.attach(U2.pin("J1-2"), "right", GND, "GND", 5.08)
for n, name in (("J1-3", "I2C_M7_SCL"), ("J1-4", "I2C_M7_SDA")):
    pt = U2.pin(n)
    s.wire(pt, (pt[0] + 5.08, pt[1]))
    s.glabel(name, pt[0] + 5.08, pt[1], 0)
pt = U2.pin("J1-5")
s.wire(pt, (pt[0] - 5.08, pt[1]))
s.glabel("INA226_ALERT", pt[0] - 5.08, pt[1], 180)

# ====================================================================== 3. 5 V outputs
J2 = s.add("Connector_Generic:Conn_01x02", "J2", "5 V > Nucleo-H743", 332.74, Y0, 0, ref_at=(332.74, Y0 - 5.0), val_at=(337.82, Y0 + 7.0),
           extra={"Description": "5 V to the NUCLEO-H743ZI2 (E5V pin and jumper CONFIRM against UM2407)"})
J3 = s.add("Connector_Generic:Conn_01x02", "J3", "5 V > C1-IO", 332.74, Y0 + 22.86, 0, ref_at=(332.74, Y0 + 17.8), val_at=(337.82, Y0 + 29.9),
           extra={"Description": "5 V for the LED buffer, radars and ring on C1-IO (D-082 item 2)"})
for J in (J2, J3):
    a, b = J.pin(1), J.pin(2)
    P5PTS.append(attach2(a, "left", 2.54, "up", P5, "+5V", 2.54))
    attach2(b, "left", 2.54, "down", GND, "GND", 2.54)


# ====================================================================== 4. branches
def branch(x0, tag, fuse_val, net, out_ref, out_val, note):
    P12PTS.append(s.attach((x0, Y1), "up", P12, "+12V_PROT"))
    f = series("Device:Fuse", "F%d" % tag, fuse_val, x0 + 12.7, Y1)
    s.wire((x0, Y1), f.pin(1))
    tapx = round(f.pin(2)[0] + 10.16, 2)
    s.wire(f.pin(2), (tapx, Y1))
    s.attach((tapx, Y1), "up", P12, net)
    s.attach((round(tapx + 7.62, 2), Y1), "up", "power:PWR_FLAG", "PWR_FLAG", 0, flag=True)
    j = s.add("Connector_Generic:Conn_01x02", out_ref, out_val, tapx + 20.32, Y1, 0,
              ref_at=(tapx + 20.32, Y1 - 5.0), val_at=(tapx + 25.4, Y1 + 7.0), extra={"Description": note})
    s.wire((tapx, Y1), (round(tapx + 7.62, 2), Y1), j.pin(1))
    attach2(j.pin(2), "left", 2.54, "down", GND, "GND", 2.54)
    return f


branch(20.32, 2, "1 A *", "+12V_C1", "J4", "12 V > C1-IO", "C1-IO own fused branch (D-082 item 2, not shared with C2)")
branch(134.62, 3, "0.5 A *", "+12V_C2", "J5", "12 V > C2 box (G5)", "C2 branch; 12 V vs +3V3_C2 on this cable is CONFIRM (G5)")
branch(248.92, 4, "2 A *", "+12V_PI", "J6", "12 V > Pi 5 box (P1)", "P1: Pi 5 own fused branch; the HCW-P715 5 V 5 A buck sits in the Pi box (S5)")

# ====================================================================== 5. battery sense + AGND
xd = 30.48
P12PTS.append(s.attach((xd, Y2), "up", P12, "+12V_PROT"))
R1 = shunt("Device:R", "R1", "100 k 1%", xd, Y2)
yn = round(R1.pin(2)[1] + 5.08, 2)
R2 = shunt("Device:R", "R2", "22 k 1%", xd, yn)
s.wire(R1.pin(2), (xd, yn))
C3 = shunt("Device:C", "C3", "10 nF", xd + 17.78, yn)
D3 = shunt("Device:D_Zener", "D3", "BZX55C3V3", xd + 38.1, yn)
s.wire((xd, yn), (xd + 17.78, yn), (xd + 38.1, yn), (xd + 50.8, yn))
s.glabel("V_BAT_SENSE", xd + 50.8, yn, 0, "output")
for part in (R2, C3, D3):
    AGNDPTS.append(s.attach(part.pin(2), "down", GNDA, "AGND"))

R4 = shunt("Device:R", "R4", "0 R", 134.62, Y2 + 5.08)
_ag = s.attach(R4.pin(1), "up", GNDA, "AGND", 0)
AGNDPTS.append(_ag)
tflag(_ag, "left")
s.attach(R4.pin(2), "down", GND, "GND", 0)

# ====================================================================== 6. 3V3 option (b)
U3 = s.add("Regulator_Linear:AMS1117-3.3", "U3", "AMS1117-3.3", 203.2, Y2 + 5.08, 0,
           ref_at=(203.2, Y2 - 3.0), val_at=(203.2, Y2 + 13.0))
vi, vo, gnd3 = U3.pin(3), U3.pin(2), U3.pin(1)
P5PTS.append(attach2(vi, "left", 5.08, "up", P5, "+5V", 2.54))
s.attach(gnd3, "down", GND, "GND", 0)
s.wire(vo, (vo[0] + 7.62, vo[1]))
s.attach((vo[0] + 7.62, vo[1]), "up", "power:+3V3", "+3V3_EXT")
F5 = series("Device:Polyfuse", "F5", "PTC 100-200 mA TBD", vo[0] + 20.32, vo[1])
s.wire((vo[0] + 7.62, vo[1]), F5.pin(1))
J7 = s.add("Connector_Generic:Conn_01x02", "J7", "3.3 V > off-box cable 1", F5.pin(2)[0] + 22.86, vo[1], 0,
           ref_at=(F5.pin(2)[0] + 22.86, vo[1] - 5.0), val_at=(F5.pin(2)[0] + 27.94, vo[1] + 7.0))
s.wire(F5.pin(2), J7.pin(1))
s.label("+3V3_CABLE1", F5.pin(2)[0] + 2.54, vo[1])
attach2(J7.pin(2), "left", 2.54, "down", GND, "GND", 2.54)

# ====================================================================== 7. D-138 key-off switch (PROPOSAL)
from helpers import Col as _Col  # noqa: E402
from gen_rest import CON as _CON, fin as _fin  # noqa: E402

head("7  D-138 KEY-OFF SWITCH  (PROPOSAL)", 440.0, 45.72,
     "KL30 high-side switch + HOLD latch + KL15 sense (D-138 item 5). Not in the 12 V path yet: feed +12V_SW to the F1 input instead of J1 when built.")
k = _Col(s, 455, 62.0, 395.0, dx=62.0, gap=4.0)
k.put(_CON(2), "J8", "KL30 (battery) / KL15 (ignition)", {"1": "+12V_KL30", "2": "~KL15_IN"})
k.hpass("Device:Fuse", "F6", "2 A *", "+12V_KL30", "~KL30_F")
k.hpass("Device:D_Schottky", "D10", "1N5822 *", "~KL30_F", "~KL30_RP", pin_l="2", pin_r="1")
k.put("Device:Q_PMOS", "Q10", "P-MOSFET switch (TBD)", {"S": "~KL30_RP", "D": "+12V_SW", "G": "~GATE"})
k.vpass("Device:R", "R10", "100 k *", "~KL30_RP", "~GATE")
k.vpass("Device:D_Zener", "D11", "12 V gate clamp *", "~KL30_RP", "~GATE")
k.put("Device:Q_NMOS", "Q11", "N-MOSFET driver (Vgs(th) <= 2.5 V, TBD)", {"D": "~GATE_PULL", "G": "~DRV", "S": "GND"})
k.hpass("Device:R", "R11", "10 k *", "~GATE", "~GATE_PULL")
k.vpass("Device:R", "R12", "100 k *", "~DRV", "GND")
k.hpass("Device:R", "R13", "10 k *", "~KL15_IN", "~KL15_G")
k.hpass("Device:D", "D12", "1N4148 (no back-feed into KL15)", "~KL15_G", "~DRV", pin_l="2", pin_r="1")
k.hpass("Device:R", "R14", "1 k *", "HOLD", "~HOLD_R")
k.hpass("Device:D", "D13", "1N4148", "~HOLD_R", "~DRV", pin_l="2", pin_r="1")
k.hpass("Device:R", "R15", "100 k *", "~KL15_IN", "KL15_SENSE")
k.vpass("Device:R", "R16", "22 k *", "KL15_SENSE", "GND")
k.vpass("Device:C", "C10", "10 nF", "KL15_SENSE", "GND")
k.vpass("Device:D_Zener", "D14", "BZX55C3V3", "KL15_SENSE", "GND")
for _n, _x in (("+12V_KL30", 540.0), ("+12V_SW", 556.0)):
    s.attach((_x, 52.0), "up", P12, _n, 0)
    s.attach((_x, 52.0), "right", "power:PWR_FLAG", "", 5.08, flag=True)
s.pending.setdefault("+12V_PROT", []).extend((p, "p") for p in P12PTS)
s.pending.setdefault("+5V", []).extend((p, "p") for p in P5PTS)
s.pending.setdefault("AGND", []).extend((p, "p") for p in AGNDPTS)
_fin(s)

# ====================================================================== notes
NOTES = [
    "NOTES AND OPEN ITEMS   (* = PROPOSAL; CONFIRM / TBD items are not decisions)",
    "1. Net names follow SCHEMATIC-README 2. 12V_FUSED, 12V_RP, +5V_BUCK and +3V3_CABLE1 are Board A internal nets (local labels).",
    "2. +5V is the net AFTER the INA226 shunt, +5V_BUCK before it. The Nucleo's own 3V3 is +3V3; the option (b) LDO rail is +3V3_EXT (never merged on purpose).",
    "3. D1 (40 V) sits behind D2, so a negative input pulse is not limited by D2: a 60 V Schottky (SS36 / SB360) is cheap margin. C1 >= 50 V (SMBJ30CA clamps 48.4 V; SM8S30A about 48 V at 136 A, about 35 V at 13 A).",
    "4. L1 is TBD in the documents; 10 uH / 3 A is a starting value (corner ~2.3 kHz with 470 uF). Check ripple and the 12V_PROT spike on the bench (B1).",
    "5. U1: set OUT to 5.0 V with a meter BEFORE connecting any load. HW-788 (if bought instead) has another size and pinout. U2: I2C pull-ups live at the controller (S3).",
    "6. F1 2 A is the Phase 0 value; the D-138 worst case is ~25 W (~2 A) and F2-F4 are unsized (current budget TBD). Recompute F1..F4 together (CONFIRM).",
    "7. The Pi 5 buck (HCW-P715) is NOT on Board A: P1 carries fused +12V_PROT to the Pi box (S5). The Pi is never fed from the LM2596 (hardware-architecture 5b.8).",
    "8. R4: single AGND-GND star point. Do not fit it if the Nucleo already ties AGND to GND (UM2407 CONFIRM). J2: E5V path and jumpers CONFIRM from UM2407 before first power-on.",
    "9. Block 6 is option (b) of SCHEMATIC-README S1: a shorted sensor cable must not pull the MCU supply down. One PTC per cable that leaves the box. Delete it if option (a) is chosen.",
    "10. Ground goes to the battery negative on its own wire (star point, no chassis return). Gate B1: bench 12-14 V, fuse + TVS + buck only, 5 V stable, reverse the input once (must not conduct).",
    "11. D2: SM8S30A (6.6 kW, PROPOSAL) replaces the SMBJ30CA (600 W) as the load-dump class clamp; the old reasoning stays in note 3 (the SMBJ only covers short spikes, an unsuppressed 400 ms dump is ~180 J). Unidirectional: D1 blocks reverse battery. SM8S30CA is the bidirectional variant.",
    "12. D-138 key-off switch: Q11 needs a logic-level N-MOSFET with Vgs(th) <= 2.5 V (datasheet maximum): the HOLD path gives only ~2.7 V at the driver (simulation: 3.0 V parts do not hold).",
]
y = 236.22
for n, line in enumerate(NOTES):
    s.text(line, 12.7, y, 1.27, bold=(n == 0))
    y += 4.4

# ====================================================================== other sheets + root
import gen_rest  # noqa: E402

os.makedirs(OUT, exist_ok=True)
rest = gen_rest.build(lib, PROJECT, ROOT, DATE, REV, OUT)
sheets = {"S0 System": rest.pop("S0 System"), "S1 Power": ("s1-power.kicad_sch", s)}
sheets.update(rest)
for _k, _off in (("S2 rt-core", 100), ("S3 Anomaly", 200), ("S4 Safety", 300), ("S5 Pi 5", 400)):
    sheets[_k][1].renumber(_off)
DESC = {"S0 System": "All boxes, cables and buses on one page", "S1 Power": "Board A power: fuse, TVS, buck, INA226, branches, battery sense",
        "S2 rt-core": "H743: dual CAN, microSD, GPS, connectivity node",
        "S3 Anomaly": "Board B: sensors, taps, NTC, wheel, spark",
        "S4 Safety": "G474: C1-IO, C1-IMU, C2, immobilizer",
        "S5 Pi 5": "Raspberry Pi 5 box: buck, INA226, MCP2515, I2S mic"}
chosen = [k for k in sheets if not ONLY or k == ONLY]
# interface nets: signal (global-label) nets that appear on two or more sheets
POWER = ("+", "GND", "AGND")
names = {k: {g[0] for g in sheets[k][1].globals} for k in chosen if k != "S0 System"}
count = {}
for k, ns in names.items():
    for n in ns:
        count[n] = count.get(n, 0) + 1
iface = {k: sorted(n for n in ns if count[n] > 1) for k, ns in names.items()} if not ONLY else {}
for k, ns in iface.items():           # hierarchical label on the first global label of each interface net
    seen = set()
    for g in sheets[k][1].globals:
        if g[0] in ns and g[0] not in seen:
            seen.add(g[0])
            sheets[k][1].hlabel(g[0], g[1], g[2], 180 if g[3] == 0 else 0)
root = Sch(lib, PROJECT, ROOT, [ROOT], PROJECT, REV, DATE, [
    "moto-bike target schematic (H743 + G474, D-118)" if not ONLY else "Standalone board project (same sheet file as in moto-bike)",
    "Pin-plan based MCU nets are PROPOSALS (h743-pin-plan, g474-pin-plan v0.1)"], paper="A2" if not ONLY else "A3")
root.text(PROJECT + (": SDV motorcycle platform, target schematic" if not ONLY else ": " + ONLY), 25.4, 20.32, 3.0, True)
if ONLY:
    k = chosen[0]
    root.sheets.append((k, sheets[k][0], 25.4, 55.88, 70.0, 25.4, "2"))
    root.text(DESC[k], 25.4, 90.0, 1.0)
else:
    root.text("Sheets are connected by name: each sheet pin is a hierarchical label inside the sheet, joined here by a root label of the same name. Power rails (+5V, +12V_PROT, GND ...) are global power symbols and need no pin.", 25.4, 28.0, 1.27)
    x0 = 25.4
    for n, k in enumerate(chosen):
        pins = iface.get(k, [])
        h = max(25.4, 2.54 * (len(pins) + 2))
        w = 80.0
        x = x0 + (n % 3) * 190
        y = 55.88 + (n // 3) * 140
        spins = [(p, "left" if i % 2 == 0 else "right", i // 2 * 2 + (i % 2)) for i, p in enumerate(pins)]
        hh = max(25.4, 2.54 * (len(pins) // 2 * 2 + 4))
        root.sheets.append((k, sheets[k][0], x, y, w, hh, str(n + 2), spins))
        root.text(DESC[k], x, y + hh + 6, 1.0)
        for p, sd, kk in spins:
            px = x if sd == "left" else x + w
            py = round(y + 2.54 * (kk + 1), 2)
            ex = px - 8.89 if sd == "left" else px + 8.89
            root.wire((px, py), (ex, py))
            root.extra_pins.append((px, py))
            root.pending.setdefault(p, []).append(((ex, py), "l"))
if not ONLY:
    from gen_rest import _skip
    sk = _skip()
    root.finalize_nets(skip=set(root.pending) if sk is None else sk)
for k in chosen:
    open(os.path.join(OUT, sheets[k][0]), "w").write(sheets[k][1].render())
open(os.path.join(OUT, PROJECT + ".kicad_sch"), "w").write(root.render())
open(os.path.join(OUT, PROJECT + ".kicad_pro"), "w").write(
    '{\n  "erc": {\n    "rule_severities": {\n      "lib_symbol_mismatch": "ignore"\n    }\n  },\n  "meta": {\n    "filename": "%s.kicad_pro",\n    "version": 3\n  },\n  "sheets": [],\n  "text_variables": {}\n}\n' % PROJECT)
LIBS = [("moto-core", "moto-core.kicad_sym"), ("moto-anomaly", "moto-anomaly.kicad_sym"), ("moto-safety", "moto-safety.kicad_sym"), ("moto-edge-hil", "moto-edge-hil.kicad_sym"), ("moto-hud", "moto-hud.kicad_sym")]
tbl = "(sym_lib_table\n  (version 7)\n"
for nick, f in LIBS:
    tbl += '  (lib (name "%s")(type "KiCad")(uri "${KIPRJMOD}/%s/%s")(options "")(descr ""))\n' % (nick, REL, f)
tbl += '  (lib (name "moto-blocks")(type "KiCad")(uri "${KIPRJMOD}/moto-blocks.kicad_sym")(options "")(descr "signal-level blocks"))\n)\n'
open(os.path.join(OUT, "sym-lib-table"), "w").write(tbl)
print("wrote", os.path.abspath(OUT))
