#!/usr/bin/env python3
"""Scaled 3D layout mock-ups (OBJ + MTL) from the module sizes of models/kicad-lib.

Boxes and cylinders only: the point is whether the parts fit, not looks. Each assembly also gets a
fit report (out-of-board / overlapping parts). Run: python3 gen_3d.py [output dir]
Units: millimetres. Axes: x right, y depth, z up.
"""
import math
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "3d-layout")
COL = dict(perf=(0.80, 0.70, 0.30), mod=(0.10, 0.30, 0.65), nuc=(0.92, 0.92, 0.92), black=(0.10, 0.10, 0.10), terminal=(0.1, 0.55, 0.2),
           box=(0.55, 0.60, 0.65), red=(0.75, 0.15, 0.15), cap=(0.15, 0.15, 0.15), pi=(0.10, 0.50, 0.25), standoff=(0.85, 0.65, 0.20),
           copper=(0.80, 0.50, 0.22), gold=(0.90, 0.75, 0.20), hole=(0.03, 0.03, 0.03), header=(0.08, 0.08, 0.08))


class Model:
    def __init__(self, name):
        self.name, self.parts = name, []   # (kind, label, color, dims)

    def box(self, label, color, x, y, z, w, d, h, check=True):
        self.parts.append(("box", label, color, (x, y, z, w, d, h), check))

    def cyl(self, label, color, x, y, z, dia, h, axis="z", n=16):
        self.parts.append(("cyl", label, color, (x, y, z, dia, h, axis, n), False))

    def perfboard(self, label, x, y, z, w, d, pitch=2.54, thick=1.6):
        """Plate + 2.54 mm hole grid with copper pads on both faces and four M3 corner holes."""
        self.box(label, "perf", x, y, z, w, d, thick, check=False)
        nx, ny = int((w - 4) // pitch) + 1, int((d - 4) // pitch) + 1
        ox, oy = x + (w - (nx - 1) * pitch) / 2, y + (d - (ny - 1) * pitch) / 2
        for i in range(nx):
            for j in range(ny):
                px, py = ox + i * pitch, oy + j * pitch
                if (px - x < 6 or x + w - px < 6) and (py - y < 6 or y + d - py < 6):
                    continue   # keep the corner free for the M3 hole
                self.cyl("pad", "copper", px, py, z + thick, 1.9, 0.06, n=8)
                self.cyl("pad", "copper", px, py, z - 0.06, 1.9, 0.06, n=8)
                self.cyl("hole", "hole", px, py, z + thick + 0.06, 1.0, 0.02, n=8)
        for cx, cy in ((x + 3.5, y + 3.5), (x + w - 3.5, y + 3.5), (x + 3.5, y + d - 3.5), (x + w - 3.5, y + d - 3.5)):
            self.cyl("M3 hole", "hole", cx, cy, z + thick + 0.06, 3.2, 0.02, n=12)

    def header(self, label, x, y, z, n, along="y", pitch=2.54):
        """Pin header: black plastic body + gold pins."""
        w, d = (2.54, n * pitch) if along == "y" else (n * pitch, 2.54)
        self.box(label + " header", "header", x, y, z, w, d, 2.5, check=False)
        for k in range(n):
            px, py = (x + 1.27, y + 1.27 + k * pitch) if along == "y" else (x + 1.27 + k * pitch, y + 1.27)
            self.cyl("pin", "gold", px, py, z - 2.5, 0.7, 11.0, n=4)

    def write(self, outdir):
        os.makedirs(outdir, exist_ok=True)
        mats = {}
        v = []
        f = []
        lines = []
        for kind, label, color, dims, _ in self.parts:
            mats[color] = COL[color]
            lines.append("g %s\nusemtl %s" % (label.replace(" ", "_"), color))
            base = len(v)
            if kind == "box":
                x, y, z, w, d, h = dims
                pts = [(x, y, z), (x + w, y, z), (x + w, y + d, z), (x, y + d, z), (x, y, z + h), (x + w, y, z + h), (x + w, y + d, z + h), (x, y + d, z + h)]
                v += pts
                for q in ((1, 4, 3, 2), (5, 6, 7, 8), (1, 2, 6, 5), (2, 3, 7, 6), (3, 4, 8, 7), (4, 1, 5, 8)):
                    lines.append("f " + " ".join(str(base + i) for i in q))
            else:
                x, y, z, dia, h, axis, n = dims
                r = dia / 2
                ring = []
                for k in range(n):
                    a = 2 * math.pi * k / n
                    c, s_ = r * math.cos(a), r * math.sin(a)
                    ring.append((c, s_))
                for end in (0, h):
                    for c, s_ in ring:
                        v.append((x + c, y + s_, z + end) if axis == "z" else (x + end, y + c, z + s_))
                for k in range(n):
                    k2 = (k + 1) % n
                    lines.append("f %d %d %d %d" % (base + k + 1, base + k2 + 1, base + n + k2 + 1, base + n + k + 1))
                lines.append("f " + " ".join(str(base + k + 1) for k in range(n)))
                lines.append("f " + " ".join(str(base + n + k + 1) for k in reversed(range(n))))
        with open(os.path.join(outdir, self.name + ".obj"), "w") as fh:
            fh.write("# %s: scaled layout mock-up, mm\nmtllib %s.mtl\n" % (self.name, self.name))
            for p in v:
                fh.write("v %.3f %.3f %.3f\n" % p)
            fh.write("\n".join(lines) + "\n")
        with open(os.path.join(outdir, self.name + ".mtl"), "w") as fh:
            for k, c in mats.items():
                fh.write("newmtl %s\nKd %.2f %.2f %.2f\n\n" % (k, *c))

    def report(self, board, label):
        """board = (x, y, w, d) region that checked parts must stay inside."""
        bx, by, bw, bd = board
        out = []
        chk = [(p[1], p[3]) for p in self.parts if p[0] == "box" and p[4]]
        area = 0.0
        for n, (x, y, z, w, d, h) in chk:
            area += w * d
            if x < bx - 0.01 or y < by - 0.01 or x + w > bx + bw + 0.01 or y + d > by + bd + 0.01:
                out.append("OUTSIDE  %s (%.1f x %.1f at %.1f,%.1f)" % (n, w, d, x, y))
        for i in range(len(chk)):
            for j in range(i + 1, len(chk)):
                (n1, a), (n2, b) = chk[i], chk[j]
                if a[0] < b[0] + b[3] and b[0] < a[0] + a[3] and a[1] < b[1] + b[4] and b[1] < a[1] + a[4] and abs(a[2] - b[2]) < max(a[5], b[5]):
                    out.append("OVERLAP  %s x %s" % (n1, n2))
        return "%s: parts %d, part footprint %.0f mm2 of %.0f mm2 (%.0f %%)\n  %s" % (
            label, len(chk), area, bw * bd, 100 * area / (bw * bd), "\n  ".join(out) or "fits")


REP = []


def cable(model, label, color, p, q, z=2.0, r=1.0):
    """Cable as two thin boxes (L shape) from point p to point q in the floor plane."""
    (x1, y1), (x2, y2) = p, q
    model.box(label, color, min(x1, x2) - r, y1 - r, z, abs(x2 - x1) + 2 * r, 2 * r, 2 * r, check=False)
    model.box(label, color, x2 - r, min(y1, y2) - r, z, 2 * r, abs(y2 - y1) + 2 * r, 2 * r, check=False)



# ---------------------------------------------------------------- Board A (5 x 7 cm perfboard)
A = Model("board-a-power")
A.perfboard("perfboard 70x70 (7x7 cm)", 0, 0, 0, 70, 70)
Z = 1.6
A.box("LM2596HVS buck (43x21)", "mod", 2, 2, Z, 43, 21, 14)
A.box("INA226 #1", "mod", 48, 2, Z, 20.5, 19.4, 5)
A.box("microSD module (42x24)", "mod", 2, 26, Z, 42, 24, 5)
A.box("SN65HVD230 #1 (rotated)", "mod", 47, 26, Z, 11, 27, 6)
A.box("SN65HVD230 #2 (rotated)", "mod", 59, 26, Z, 11, 27, 6)
A.header("INA226 J1", 48, 6, Z - 0.0, 6, "y")
A.header("microSD J1", 2, 28, Z, 6, "x")
A.header("SN65 #1 J1", 47, 28, Z, 4, "y")
A.header("SN65 #2 J1", 59, 28, Z, 4, "y")
for cx, cy in ((3.5, 3.5), (66.5, 3.5), (3.5, 66.5), (66.5, 66.5)):
    A.cyl("M3 standoff 20 mm", "standoff", cx, cy, -20, 5.5, 20, n=6)
A.box("G1 screw terminal 5 mm", "terminal", 2, 56, Z, 10, 8, 10)
A.box("D1 1N5822 (DO-201, horizontal)", "black", 14, 56, Z, 10, 5.5, 5.5)
A.box("D2 SMBJ30CA", "black", 14, 63, Z, 5.5, 4, 3)
A.box("L1 10uH 3A (est.)", "black", 27, 55, Z, 12, 12, 10)
A.cyl("C1 470uF 63V", "cap", 56, 61, Z, 13, 20)
A.box("divider R1/R2/C3/D3 + 0R (est.)", "black", 40, 57, Z, 11, 9, 4)
REP.append(A.report((0, 0, 70, 70), "Board A 7x7 cm: modules + main passives (fuse is the in-line G1 holder; C2/R pull-ups not counted)"))

# ---------------------------------------------------------------- Board B (7 x 9 cm)
B = Model("board-b-anomaly")
B.perfboard("perfboard 70x90", 0, 0, 0, 90, 70)
B.box("PC817 4-ch", "mod", 2, 2, Z, 48, 41, 12)
B.box("MAX31856", "mod", 54, 2, Z, 20, 25, 6)
B.box("expansion port JST-XH", "terminal", 54, 40, Z, 25, 8, 8)
REP.append(B.report((0, 0, 90, 70), "Board B (modules only; NTC/spark/wheel passives and 74HC14 not placed)"))

# ---------------------------------------------------------------- Main box (170 x 120 x 55 interior)
M = Model("main-box-layout")
M.box("main box 170x120x55 (floor)", "box", 0, 0, -2, 170, 120, 2, check=False)
for (x, y, w, d, h, n) in ((0, 0, 170, 2, 55, "wall front"), (0, 118, 170, 2, 55, "wall back"), (0, 0, 2, 120, 55, "wall left"), (168, 0, 2, 120, 55, "wall right")):
    M.box(n, "box", x, y, 0, w, d, h, check=False)
M.box("NUCLEO-H743ZI2", "nuc", 10, 8, 8, 133.34, 70, 14, check=False)
for (x, y) in ((12, 10), (140, 10), (12, 74), (140, 74)):
    M.cyl("standoff M3x8", "standoff", x, y, 0, 6, 8)
M.perfboard("Board A 70x70 (mezzanine)", 10, 8, 30, 70, 70)
M.perfboard("Board B 70x90 (mezzanine)", 80, 8, 30, 90, 70)
REP.append("Main box: Nucleo-H743 + Board A (70x70) + Board B (70x90) side by side = 160 mm of the 170 mm inner length; stack ~31 mm, "
           "~24 mm free under the lid. NUCLEO-G474RE and C1-IO moved to their own box (safety-box-layout): the strip beside the "
           "Nucleo is only 50 mm deep, the G474 needs 70 mm.")

# ---------------------------------------------------------------- Safety box (G474 + C1-IO)
S = Model("safety-box-layout")
S.box("safety box 170x120x55 (floor; product CONFIRM)", "box", 0, 0, -2, 170, 120, 2, check=False)
S.box("NUCLEO-G474RE 82.5x70", "nuc", 8, 8, 8, 82.5, 70, 14)
S.perfboard("C1-IO 60x40", 98, 8, 8, 60, 40)
S.box("SN65HVD230 #3 (on C1-IO)", "mod", 100, 52, 8, 27, 11, 6)
S.box("terminal tails / Deutsch (est.)", "terminal", 98, 90, 8, 60, 20, 12)
REP.append(S.report((2, 2, 166, 116), "Safety box (G474 + C1-IO + transceiver #3)"))

# ---------------------------------------------------------------- Pi box
P = Model("pi5-box-layout")
P.box("Pi box 170x120x55 (floor)", "box", 0, 0, -2, 170, 120, 2, check=False)
P.box("Raspberry Pi 5", "pi", 10, 10, 6, 85, 56, 17, check=False)
P.perfboard("perfboard 6x8 (mezzanine)", 10, 10, 26, 80, 60)
P.box("HCW-P715 54x29", "mod", 12, 12, 27.6, 54, 29, 18)
P.box("INA226 #2", "mod", 56, 44, 27.6, 20.5, 19.4, 5)
P.box("MCP2515 40x28", "mod", 12, 42, 27.6, 40, 28, 12)
for k, (x, y) in enumerate(((12, 12), (88, 12), (12, 64), (88, 64))):
    P.cyl("column M2.5x20", "standoff", x - 1, y - 1, 6, 5, 20)
REP.append(P.report((10, 10, 80, 60), "Pi box mezzanine"))

# ---------------------------------------------------------------- whole system (exploded floor layout, positions are NOT bike positions: Q-034)
Y = Model("system-layout")
Y.box("floor plan (exploded)", "box", -20, -20, -2, 480, 330, 2, check=False)
Y.box("MAIN BOX 170x120x55", "box", 0, 0, 0, 170, 120, 55, check=False)
Y.box("Nucleo-H743", "nuc", 8, 8, 8, 133.34, 70, 14, check=False)
Y.box("Board A 70x70", "perf", 8, 8, 30, 70, 70, 1.6, check=False)
Y.box("Board B 70x90", "perf", 80, 8, 30, 90, 70, 1.6, check=False)
Y.box("SAFETY BOX 170x120x55", "box", 200, 0, 0, 170, 120, 55, check=False)
Y.box("NUCLEO-G474RE", "nuc", 208, 8, 8, 82.5, 70, 14, check=False)
Y.box("C1-IO", "perf", 296, 8, 8, 60, 40, 14, check=False)
Y.box("Pi 5 BOX 170x120x55", "box", 0, 150, 0, 170, 120, 55, check=False)
Y.box("Raspberry Pi 5", "pi", 8, 158, 6, 85, 56, 17, check=False)
Y.box("Pi mezzanine 80x60", "perf", 8, 158, 26, 80, 60, 1.6, check=False)
Y.box("C1-IMU BOX (small IP65, size CONFIRM)", "box", 200, 150, 0, 70, 60, 35, check=False)
Y.box("MPU-6500 (G474 IMU)", "mod", 210, 160, 8, 15, 25, 4, check=False)
Y.box("C2 BOX (small IP65, size CONFIRM)", "box", 290, 150, 0, 70, 60, 35, check=False)
Y.box("MPU-6590 (C2)", "mod", 300, 160, 8, 15, 25, 4, check=False)
Y.box("DLC adapter", "terminal", 400, 20, 0, 40, 18, 10, check=False)
Y.box("sensors (ADXL x2, EGT, NTC, ACS758, LJ12A3)", "mod", 400, 60, 0, 40, 40, 12, check=False)
Y.box("bike loom: radars, rings, mirror LEDs, indicators, starter relay", "terminal", 400, 150, 0, 40, 50, 12, check=False)
cable(Y, "G2 DLC (< 50 cm)", "red", (170, 40), (400, 29), 6)
cable(Y, "G6f sensors", "red", (170, 90), (400, 80), 10)
cable(Y, "G3 platform CAN to safety box", "standoff", (170, 30), (200, 30), 14)
cable(Y, "G3 platform CAN to Pi box", "standoff", (85, 120), (85, 150), 14)
cable(Y, "P1 12 V to Pi box", "red", (60, 120), (60, 150), 8)
cable(Y, "G4 shielded to C1-IMU", "gold", (285, 120), (285, 150), 8)
cable(Y, "G5 shielded to C2", "gold", (170, 100), (325, 150), 8)
cable(Y, "bike loom (rings, radars, mirrors, taps, relay)", "red", (370, 70), (400, 175), 6)
M.write(OUT) if False else None
for m in (A, B, M, S, P, Y):
    m.write(OUT)
open(os.path.join(OUT, "FIT-REPORT.txt"), "w").write("\n\n".join(REP) + "\n")
print("\n\n".join(REP))
