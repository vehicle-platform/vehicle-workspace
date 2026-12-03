#!/usr/bin/env python3
"""Place every enclosure, sensor and cable run on the Meshy CL250-like mesh (first placement pass, Q-034 still open).

    python3 gen_bike_3d.py [out dir]      default: <workspace>/models/3d-layout/bike/ (the OBJ is big: git-ignored)

The mesh is AI generated, not CAD of the CL250: it is scaled to ~the official size and ALL positions below are placeholders
chosen from hardware-integration.md 4.1 (layout (c)/(d)/(f)) and the sensor list of the procurement file. Real positions come from
the M1-M16 measurements. Axes: x towards the rear (front wheel at -x), y up (ground = 0), z to the LEFT, millimetres.
Outputs: bike-integration.obj/.mtl, bike-side.svg, bike-top.svg, placement-table.md
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))                 # the checkout that holds this script (worktree or main)
WS = os.path.abspath(os.path.join(ROOT, ".."))
if os.path.basename(os.path.dirname(WS)) == "worktrees":              # .../vehicle-platform/.claude/worktrees/<topic>
    WS = os.path.abspath(os.path.join(WS, "..", "..", ".."))
SRC = os.path.join(WS, "models", "Meshy_AI_Yellow_Action_Scrambler_20261020_generate_obj", "Meshy_AI_Yellow_Action_Scrambler_20261020_generate.obj")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "3d-layout", "bike")
S, GY = 1160.0, 0.59
COL = dict(bike=(0.62, 0.62, 0.60), box=(0.15, 0.45, 0.80), pi=(0.10, 0.60, 0.30), safety=(0.85, 0.20, 0.20), imu=(0.95, 0.75, 0.10), sens=(0.55, 0.20, 0.70),
           wheel=(0.95, 0.50, 0.10), led=(0.90, 0.90, 0.20), wire=(0.1, 0.1, 0.1), cabred=(0.9, 0.1, 0.1), cabblue=(0.2, 0.3, 0.9), shield=(0.3, 0.3, 0.35), can=(0.95, 0.85, 0.2))


def P(x, y, z):    # mesh units -> mm (y up from the ground)
    return (x * S, (y + GY) * S, z * S)


# (name, class, mesh-unit centre, size mm (sx, sy, sz), enclosure/where)
PARTS = [
    ("Main box H743+A+B 170x120x55", "box", P(0.80, 0.00, 0.03), (170, 55, 120), "rear tray (c), glands down"),
    ("Safety box G474+C1-IO 170x120x55", "safety", P(0.30, -0.02, 0.37), (170, 120, 55), "left carrier plate (d)"),
    ("Pi 5 box 170x120x55", "pi", P(-0.30, -0.34, 0.30), (120, 170, 55), "left crash bar (f)"),
    ("C1-IMU box (rigid)", "imu", P(0.02, -0.12, 0.04), (70, 35, 60), "frame spine near CG"),
    ("C2 box (rigid)", "imu", P(0.02, -0.12, -0.04), (70, 35, 60), "frame spine near CG"),
    ("DLC (J1962)", "sens", P(0.14, -0.04, -0.12), (40, 15, 18), "under the seat near the battery"),
    ("ADXL345 engine", "sens", P(0.10, -0.34, -0.12), (25, 12, 20), "crankcase"),
    ("ADXL345 swingarm", "sens", P(0.52, -0.34, 0.08), (25, 12, 20), "swingarm"),
    ("EGT probe (K-type, M6 bung)", "sens", P(-0.10, -0.30, -0.20), (60, 6, 6), "exhaust header, right"),
    ("MLX90614 (IR)", "sens", P(0.50, -0.44, 0.10), (17, 11, 11), "aimed at the rear brake disc / chain"),
    ("ACS758 battery current", "sens", P(0.20, -0.10, 0.13), (38, 30, 20), "starter cable, left under seat"),
    ("Starter relay + latching relay", "sens", P(0.20, -0.08, -0.10), (40, 30, 30), "near the battery"),
    ("LJ12A3 front wheel", "wheel", P(-0.74, -0.30, 0.03), (60, 12, 12), "fork, at the disc/sprocket bolts"),
    ("LJ12A3 rear wheel", "wheel", P(0.56, -0.40, 0.05), (60, 12, 12), "swingarm"),
    ("Spark-lead pickup", "sens", P(-0.04, -0.14, -0.05), (26, 14, 14), "plug lead, >= 15 cm from the electronics"),
    ("NTC regulator/rectifier", "sens", P(0.34, -0.18, 0.10), (12, 6, 6), "heatsink"),
    ("NTC battery terminal", "sens", P(0.20, -0.07, 0.12), (12, 6, 6), "battery +"),
    ("NTC sump (drain plug)", "sens", P(0.08, -0.50, 0.00), (30, 24, 24), "oil drain plug"),
    ("NTC radiator hose", "sens", P(-0.16, -0.24, -0.12), (12, 6, 6), "hose / fins"),
    ("VL53L1X fork", "sens", P(-0.62, -0.05, 0.08), (25, 13, 13), "front suspension"),
    ("VL53L1X rear", "sens", P(0.48, -0.30, 0.00), (25, 13, 13), "rear suspension"),
    ("AS5600 + sprocket magnet", "sens", P(0.26, -0.42, 0.14), (23, 23, 8), "countershaft sprocket"),
    ("TPMS front (BLE)", "wheel", P(-0.80, -0.50, 0.02), (20, 24, 20), "valve"),
    ("TPMS rear (BLE)", "wheel", P(0.60, -0.50, -0.02), (20, 24, 20), "valve"),
    ("Pi Camera 3 (lane keeping)", "sens", P(-0.86, 0.05, 0.00), (25, 24, 20), "headlight / front fairing"),
    ("INMP441 engine mic", "sens", P(0.06, -0.32, 0.06), (14, 14, 8), "frame next to the engine"),
    ("LED ring L (cornering)", "led", P(-0.28, 0.46, 0.34), (37, 37, 8), "left mirror / bar end"),
    ("LED ring R (cornering)", "led", P(-0.28, 0.46, -0.34), (37, 37, 8), "right mirror / bar end"),
    ("Mirror blind-spot LED L", "led", P(-0.30, 0.50, 0.30), (8, 8, 8), "left mirror"),
    ("Mirror blind-spot LED R", "led", P(-0.30, 0.50, -0.30), (8, 8, 8), "right mirror"),
    ("Rear radar L (HLK-LD2451)", "sens", P(0.95, 0.00, 0.10), (35, 18, 18), "tail, rear hub"),
    ("Rear radar R (HLK-LD2451)", "sens", P(0.95, 0.00, -0.10), (35, 18, 18), "tail, rear hub"),
    ("Indicator tap L", "sens", P(0.88, 0.02, 0.12), (12, 8, 8), "rear indicator feed (tap, not cut)"),
    ("Indicator tap R", "sens", P(0.88, 0.02, -0.12), (12, 8, 8), "rear indicator feed (tap, not cut)"),
    ("PN532 NFC reader", "sens", P(-0.34, 0.26, 0.00), (43, 41, 8), "under the tank cover / dash"),
    ("GPS antenna NEO-M8N", "sens", P(0.30, 0.20, 0.00), (26, 36, 10), "tail, clear sky view"),
]
# cable runs: (from part, to part, colour)
LINKS = [("ADXL345 engine", "Main box H743+A+B 170x120x55", "shield"), ("ADXL345 swingarm", "Main box H743+A+B 170x120x55", "shield"),
         ("EGT probe (K-type, M6 bung)", "Main box H743+A+B 170x120x55", "shield"), ("MLX90614 (IR)", "Main box H743+A+B 170x120x55", "shield"),
         ("ACS758 battery current", "Main box H743+A+B 170x120x55", "cabred"), ("LJ12A3 front wheel", "Main box H743+A+B 170x120x55", "shield"),
         ("LJ12A3 rear wheel", "Main box H743+A+B 170x120x55", "shield"), ("Spark-lead pickup", "Main box H743+A+B 170x120x55", "shield"),
         ("NTC regulator/rectifier", "Main box H743+A+B 170x120x55", "cabblue"), ("NTC battery terminal", "Main box H743+A+B 170x120x55", "cabblue"),
         ("NTC sump (drain plug)", "Main box H743+A+B 170x120x55", "cabblue"), ("NTC radiator hose", "Main box H743+A+B 170x120x55", "cabblue"),
         ("VL53L1X fork", "Main box H743+A+B 170x120x55", "shield"), ("VL53L1X rear", "Main box H743+A+B 170x120x55", "shield"),
         ("AS5600 + sprocket magnet", "Main box H743+A+B 170x120x55", "shield"), ("DLC (J1962)", "Main box H743+A+B 170x120x55", "can"),
         ("C1-IMU box (rigid)", "Safety box G474+C1-IO 170x120x55", "shield"), ("C2 box (rigid)", "Main box H743+A+B 170x120x55", "shield"),
         ("Main box H743+A+B 170x120x55", "Safety box G474+C1-IO 170x120x55", "can"), ("Main box H743+A+B 170x120x55", "Pi 5 box 170x120x55", "can"),
         ("Pi Camera 3 (lane keeping)", "Pi 5 box 170x120x55", "shield"), ("INMP441 engine mic", "Pi 5 box 170x120x55", "shield"),
         ("LED ring L (cornering)", "Safety box G474+C1-IO 170x120x55", "cabblue"), ("LED ring R (cornering)", "Safety box G474+C1-IO 170x120x55", "cabblue"),
         ("Mirror blind-spot LED L", "Safety box G474+C1-IO 170x120x55", "cabred"), ("Mirror blind-spot LED R", "Safety box G474+C1-IO 170x120x55", "cabred"),
         ("Rear radar L (HLK-LD2451)", "Safety box G474+C1-IO 170x120x55", "shield"), ("Rear radar R (HLK-LD2451)", "Safety box G474+C1-IO 170x120x55", "shield"),
         ("Indicator tap L", "Safety box G474+C1-IO 170x120x55", "cabred"), ("Indicator tap R", "Safety box G474+C1-IO 170x120x55", "cabred"),
         ("PN532 NFC reader", "Safety box G474+C1-IO 170x120x55", "shield"), ("Starter relay + latching relay", "Safety box G474+C1-IO 170x120x55", "cabred"),
         ("GPS antenna NEO-M8N", "Main box H743+A+B 170x120x55", "shield")]
byname = {p[0]: p for p in PARTS}


def route(a, b):
    """Manhattan path in 3D: along y first (up to the frame line), then x, then z, offset per link to keep runs apart."""
    (ax, ay, az), (bx, by, bz) = byname[a][2], byname[b][2]
    return [(ax, ay, az), (ax, ay, az), (bx, ay, az), (bx, ay, bz), (bx, by, bz)]


def main():
    os.makedirs(OUT, exist_ok=True)
    pts = []
    nv = 0
    with open(SRC) as src, open(os.path.join(OUT, "bike-integration.obj"), "w") as out:
        out.write("# CL250-like mesh (Meshy) scaled to mm + platform placement\nmtllib bike-integration.mtl\ng bike\nusemtl bike\n")
        for line in src:
            if line.startswith("v "):
                p = line.split()
                X, Y, Z = P(float(p[1]), float(p[2]), float(p[3]))
                out.write("v %.1f %.1f %.1f\n" % (X, Y, Z))
                nv += 1
                if nv % 3 == 0:
                    pts.append((X, Y, Z))
            elif line.startswith("f "):
                out.write("f " + " ".join(t.split("/")[0] for t in line.split()[1:]) + "\n")

        def box(name, mat, c, s):
            nonlocal nv
            out.write("g %s\nusemtl %s\n" % (name.split(" (")[0].replace(" ", "_").replace("/", "_"), mat))
            for dx in (-1, 1):
                for dy in (-1, 1):
                    for dz in (-1, 1):
                        out.write("v %.1f %.1f %.1f\n" % (c[0] + dx * s[0] / 2, c[1] + dy * s[1] / 2, c[2] + dz * s[2] / 2))
            b = nv
            nv += 8
            for q in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)):
                out.write("f " + " ".join(str(b + i + 1) for i in q) + "\n")
        for name, cls, c, s, where in PARTS:
            box(name, cls, c, s)
        paths = []
        for k, (a, b, col) in enumerate(LINKS):
            path = route(a, b)
            paths.append((col, path))
            for p1, p2 in zip(path, path[1:]):
                if p1 == p2:
                    continue
                c = tuple((u + v) / 2 for u, v in zip(p1, p2))
                s = tuple(abs(u - v) + 5 for u, v in zip(p1, p2))
                box("cable_%d" % k, col, c, s)
    with open(os.path.join(OUT, "bike-integration.mtl"), "w") as m:
        for k, c in COL.items():
            m.write("newmtl %s\nKd %.2f %.2f %.2f\n\n" % (k, *c))
    # ------------------------------------------------ SVG views (side: x,y ; top: x,z) to check the placement without a 3D viewer
    def svg(fname, ax, ay, flip_y, w=700, h=420):
        xs = [p[ax] for p in pts]
        ys = [p[ay] for p in pts]
        x0, x1, y0, y1 = min(xs) - 50, max(xs) + 50, min(ys) - 50, max(ys) + 50
        sc = min(w / (x1 - x0), h / (y1 - y0))

        def T(p):
            u = (p[ax] - x0) * sc
            v = ((y1 - p[ay]) if flip_y else (p[ay] - y0)) * sc
            return u, v
        o = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d"><rect width="100%%" height="100%%" fill="white"/>' % (w, h, w, h)]
        o += ['<circle cx="%.1f" cy="%.1f" r="0.5" fill="#cfcfcf"/>' % T(p) for p in pts]
        for col, path in paths:
            r, g, b = [int(255 * v) for v in COL[col]]
            o.append('<polyline fill="none" stroke="rgb(%d,%d,%d)" stroke-width="1.2" points="%s"/>' % (r, g, b, " ".join("%.1f,%.1f" % T(p) for p in path)))
        for name, cls, c, s, where in PARTS:
            r, g, b = [int(255 * v) for v in COL[cls]]
            u, v = T(c)
            wpx, hpx = max(s[ax], 10) * sc, max(s[ay], 10) * sc
            o.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="rgb(%d,%d,%d)" fill-opacity="0.75" stroke="black" stroke-width="0.6"/>' % (u - wpx / 2, v - hpx / 2, wpx, hpx, r, g, b))
            o.append('<text x="%.1f" y="%.1f" font-size="5" font-family="Helvetica">%s</text>' % (u + wpx / 2 + 2, v + 3, name.split(" (")[0][:26]))
        o.append("</svg>")
        open(os.path.join(OUT, fname), "w").write("\n".join(o))
    svg("bike-side.svg", 0, 1, True)
    svg("bike-top.svg", 0, 2, False)
    with open(os.path.join(OUT, "placement-table.md"), "w") as t:
        t.write("# Placement pass 1 (placeholders, Q-034 open)\n\n| Part | Where (proposal) | x mm | y mm | z mm |\n|---|---|---|---|---|\n")
        for name, cls, c, s, where in PARTS:
            t.write("| %s | %s | %.0f | %.0f | %.0f |\n" % (name, where, *c))
    print("wrote", OUT, "vertices", nv, "parts", len(PARTS), "cables", len(LINKS))


main()
