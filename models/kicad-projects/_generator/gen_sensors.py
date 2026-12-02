"""Sensor / peripheral 3D models (VRML, mm) and cable runs for the system assembly (gen_assembly.py)."""
import math
import os

import gen_pcb as G

G.COLORS.update(shield=(0.22, 0.22, 0.26), cabred=(0.80, 0.12, 0.12), cabblue=(0.15, 0.30, 0.85), ntcor=(0.85, 0.45, 0.10), lens=(0.05, 0.05, 0.08),
                led=(0.95, 0.95, 0.85), ledred=(0.9, 0.1, 0.1), ferrite=(0.12, 0.12, 0.12))

# name: (w, d, parts, base colour). Sizes follow models/kicad-lib (module board sizes); details are approximate.
HP = G.header_parts
SENSORS = {
    # approximate parts without public STEP files (dimensions from typical data sheets; verify against the purchased part)
    "dt2": (26, 16, [("box", "black", 0, 0, 8.5, 26, 16, 17), ("box", "shield", 8, 0, 17.4, 8, 14, 1.2), ("cyl", "black", -16, 0, 8.0, 7.0, 10.0)], None),
    "dt8": (37, 22, [("box", "black", 0, 0, 10.0, 37, 22, 20), ("box", "shield", 12, 0, 20.4, 10, 18, 1.2), ("cyl", "black", -22, 0, 9.0, 9.0, 10.0)], None),
    "ferrite": (32, 22, [("box", "ferrite", 0, 0, 9.0, 30, 22, 18), ("cylx", "shield", 0, 0, 9.0, 6.0, 44.0)], None),
    "pressure": (40, 24, [("cyl", "alu", 0, 0, 4.0, 22.0, 8.0), ("cyl", "alu", 0, 0, 16.0, 18.0, 16.0), ("box", "black", 0, 0, 28.0, 14, 10, 10)], None),
    "pot": (110, 16, [("box", "black", 0, 0, 5.0, 100, 14, 10), ("cylx", "alu", 40, 0, 5.0, 4.0, 60.0), ("box", "gold", -50, 0, 10.4, 6, 10, 0.8)], None),
    "ws2812strip": (100, 12, [("box", "white", 0, 0, 1.0, 100, 10, 2.0)] + [("box", "led", -45 + 16.7 * k, 0, 2.6, 5.0, 5.0, 1.2) for k in range(6)], None),
    "canhat": (65, 56.5, [("box", "green", -22, -18, 6.5, 12, 16, 13), ("box", "green", -22, 0, 6.5, 12, 16, 13), ("box", "black", 6, 8, 0.9, 10, 10, 1.8),
                          ("box", "black", 24, -10, 0.9, 8, 8, 1.8), ("box", "header", 0, 24.5, 4.25, 50.8, 5.08, 8.5)], "pcb"),
    "aihat": (65, 56.5, [("box", "alu", 0, -2, 5.0, 30, 30, 10), ("box", "black", 22, 20, 0.9, 12, 3, 1.8), ("box", "header", 0, 24.5, 4.25, 50.8, 5.08, 8.5)], "pcb"),
    "vl53l1x": (25, 13, [("box", "black", -5, 0, 1.0, 6, 3, 2.0), ("box", "lens", 5, 0, 1.2, 8, 8, 2.4)] + HP(-10, 5, 6, "x"), "pcb"),
    "as5600": (23, 23, [("box", "black", 0, 0, 0.6, 5, 5, 1.2), ("cyl", "gold", 0, 0, 4.0, 6.0, 2.0)] + HP(-7.6, -9.5, 7, "x"), "pcb"),
    "spark": (60, 30, [("cylx", "black", 0, 0, 8.0, 14.0, 40.0), ("box", "cabred", 0, 0, 2.0, 26, 6, 4)], None),
    "tpms": (20, 20, [("cyl", "black", 0, 0, 12.0, 17.0, 24.0), ("cyl", "gold", 0, 0, 25.0, 12.0, 4.0)], None),
    "bung": (20, 20, [("cyl", "alu", 0, 0, 5.0, 16.0, 10.0), ("cylx", "alu", 0, 0, 14.0, 6.0, 30.0)], None),
    "sump": (30, 24, [("cyl", "alu", 0, 0, 4.0, 24.0, 8.0), ("box", "ntcor", 0, 0, 10.0, 6, 6, 4)], None),
    "adxl345": (20, 16, HP(-5.0, -6.5, 8, "x")[:0] + [("box", "black", 2, 1, 0.5, 4, 4, 1.0)] + HP(-8.9, 6.0, 8, "x"), "pcb"),
    "mlx90614": (11, 17, [("cyl", "alu", 0, -3, 2.5, 8.5, 5.0), ("box", "black", 0, 5, 0.4, 3, 3, 0.8)] + HP(-3.8, 7.5, 4, "x"), "pcb"),
    "bme280": (15, 12, [("box", "alu", 0, 0, 0.5, 3, 3, 1.0)] + HP(-7.6, 4.5, 6, "x"), "pcb"),
    "acs758": (38, 30, [("box", "black", 0, 3, 2, 14, 10, 4), ("box", "green", -14, -9, 7, 10, 10, 14), ("box", "green", 14, -9, 7, 10, 10, 14)] + HP(-3.8, 12, 3, "x"), "pcb"),
    "lj12a3": (60, 12, [("cylx", "alu", 0, 0, 6.0, 12, 60.0), ("box", "black", 28, 0, 6.0, 6, 6, 6)], None),
    "probe": (60, 6, [("cylx", "alu", -10, 0, 1.5, 3.0, 40.0), ("box", "black", 22, 0, 3, 14, 7, 5)], None),
    "ntc": (12, 6, [("cyl", "ntcor", -3, 0, 2.0, 4.5, 4.0), ("box", "black", 3, 0, 1.0, 6, 3, 2)], None),
    "radar": (35, 18, [("box", "white", 3, 0, 0.8, 24, 13, 1.0), ("box", "black", -13, 0, 0.8, 5, 6, 1.4)] + HP(-16, 6.5, 4, "x")[:0], "pcb"),
    "ring": (37, 37, [("box", "led", 15 * math.cos(2 * math.pi * k / 12), 15 * math.sin(2 * math.pi * k / 12), 0.8, 3.5, 3.5, 1.6) for k in range(12)], "pcb"),
    "ledmirror": (8, 8, [("cyl", "ledred", 0, 0, 2.0, 5.0, 4.0)], None),
    "tap": (12, 8, [("box", "black", 0, 0, 3, 10, 6, 6), ("box", "gold", 0, 0, 7, 6, 3, 2)], None),
    "relay": (29, 12.7, [("box", "blue", 0, 0, 7.5, 27, 11, 15), ("box", "gold", -9, 0, 15.5, 2, 6, 1), ("box", "gold", 9, 0, 15.5, 2, 6, 1)], None),
    "pn532": (43, 41, [("box", "white", 0, 3, 0.4, 30, 22, 0.8), ("box", "black", -14, -14, 0.8, 7, 7, 1.6)] + HP(-9, -16, 4, "x"), "pcb"),
    "camera": (25, 24, [("box", "black", 0, 0, 3, 8.5, 8.5, 6), ("cyl", "lens", 0, 0, 9.0, 9.0, 6.0), ("box", "white", 0, -11.5, 0.8, 14, 2, 0.4)], "pcb"),
    "mic": (14, 14, [("cyl", "alu", 0, 0, 0.9, 3.0, 1.8)] + HP(-2.6, 5.0, 3, "x"), "pcb"),
    "dlc": (40, 18, [("box", "black", 0, 0, 7.5, 40, 18, 15), ("box", "gold", 0, 0, 15.2, 30, 8, 0.6)], None),
}


def write_sensor_wrls(outdir):
    paths = {}
    G.OUT = outdir
    for n, (w, d, parts, base) in SENSORS.items():
        parts = [p for p in parts]
        paths[n] = G.wrl("s_" + n, w, d, parts, base)
    return paths


def tubes(sub, color, pts, z=3.0, r=1.4):
    """Cable as a chain of boxes along the 2D path pts (system coordinates, y down); sub = footprint-space wrl nodes list."""
    out = []
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        out.append(("box", color, (x1 + x2) / 2, -(y1 + y2) / 2, z, abs(x2 - x1) + 2 * r, abs(y2 - y1) + 2 * r, 2 * r))
    return out
