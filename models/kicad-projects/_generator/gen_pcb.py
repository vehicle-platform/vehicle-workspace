#!/usr/bin/env python3
"""Board A as a KiCad PCB (perfboard) for the 3D viewer: real footprints + 3D models from KiCad's libraries,
detailed VRML models for the hobby modules. Output: models/3d-layout/board-a/board-a.kicad_pcb (+ wrl/).

    python3 gen_pcb.py   then   kicad-cli pcb export glb|step ...   or open the file in KiCad (View > 3D Viewer).
"""
import os
import re
import uuid

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "3d-layout", "board-a")
FP = "/Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints"
NS = uuid.UUID("0b7d9c0e-6f6a-4a4e-9d3a-1f2e3c4d5e6f")
PITCH = 2.54


def U(*a):
    return str(uuid.uuid5(NS, "/".join(map(str, a))))


# ---------------------------------------------------------------- VRML module models (mm, z up)
COLORS = dict(pcb=(0.05, 0.25, 0.60), header=(0.08, 0.08, 0.08), nuc=(0.93, 0.93, 0.95), pigreen=(0.05, 0.45, 0.18), usbblue=(0.1, 0.25, 0.85), alu=(0.62, 0.64, 0.68), red=(0.8, 0.1, 0.1), btn=(0.1, 0.2, 0.7), black=(0.08, 0.08, 0.08), silver=(0.75, 0.75, 0.78), gold=(0.90, 0.75, 0.20),
              green=(0.10, 0.55, 0.20), cap=(0.12, 0.12, 0.14), blue=(0.1, 0.2, 0.8), orange=(0.85, 0.45, 0.10), white=(0.9, 0.9, 0.9))


def wrl(name, w, d, parts, base="pcb"):
    """base: PCB colour. parts: ('box', color, cx, cy, cz, sx, sy, sz) | ('cyl', color, cx, cy, cz, dia, h). cz = centre height above the board top."""
    o = ["#VRML V2.0 utf8\n"]

    def mat(c):
        r, g, b = COLORS[c]
        return "appearance Appearance { material Material { diffuseColor %.2f %.2f %.2f specularColor 0.4 0.4 0.4 shininess 0.4 } }" % (r, g, b)

    lift = 1.6 if base else 0.0
    items = ([("box", base, 0, 0, 0.8, w, d, 1.6)] if base else []) + [(p[0], p[1], p[2], p[3], lift + p[4], *p[5:]) for p in parts]
    for it in items:
        if it[0] == "box":
            _, c, x, y, z, sx, sy, sz = it
            o.append("Transform { translation %.3f %.3f %.3f children Shape { %s geometry Box { size %.3f %.3f %.3f } } }\n" % (x, y, z, mat(c), sx, sy, sz))
        else:
            kind, c, x, y, z, dia, h = it
            rot = {"cyl": "1 0 0 1.5708", "cylx": "0 0 1 1.5708"}[kind]
            o.append("Transform { translation %.3f %.3f %.3f rotation %s children Shape { %s geometry Cylinder { radius %.3f height %.3f } } }\n" % (x, y, z, rot, mat(c), dia / 2, h))
    path = os.path.join(OUT, "wrl", name + ".wrl")
    open(path, "w").write("".join(o))
    return path


def header_parts(x, y, n, along="y", z=0.0):
    """black 2.54 mm header body with gold pins sticking up."""
    out = []
    for k in range(n):
        cx, cy = (x, y + k * PITCH) if along == "y" else (x + k * PITCH, y)
        out.append(("box", "black", cx, cy, z + 1.25, 2.5, 2.5, 2.5))
        out.append(("box", "gold", cx, cy, z + 5.5, 0.6, 0.6, 6.0))
    return out


MODULES = {
    # name: (w, d, parts)
    "LM2596HVS": (43, 21, [("box", "green", -17.5, 6.5, 6, 9, 8, 12), ("box", "green", -17.5, -6.5, 6, 9, 8, 12), ("box", "green", 17.5, 6.5, 6, 9, 8, 12),
                           ("box", "green", 17.5, -6.5, 6, 9, 8, 12), ("cyl", "cap", -5, 4, 6, 10, 12), ("cyl", "cap", 6, 4, 6, 8, 12),
                           ("box", "orange", 0, -5, 4.5, 11, 11, 9), ("box", "black", 8, -6, 1.5, 9, 7, 3), ("box", "blue", -7, -6, 2.5, 7, 4.5, 5)]),
    "INA226": (20.5, 19.4, [("box", "black", 0, 1, 0.5, 4, 4, 1.0), ("box", "blue", 0, -5, 2, 10, 4, 4), ("box", "green", 0, 7, 2.5, 10, 7, 5)] + header_parts(-6.35, -7.5, 6, "x")),
    "SN65HVD230": (27, 11, [("box", "black", 0, 0, 0.8, 5, 4, 1.6)] + header_parts(-6.35, 3.5, 4, "x") + [("box", "blue", 8, -2, 1.5, 3, 5, 3)]),
    "MICROSD": (42, 24, [("box", "silver", 12, 0, 1.5, 16, 15, 3.0), ("box", "black", -10, 6, 0.5, 5, 5, 1.0)] + header_parts(-15.0, -8.5, 6, "x")),
}

MODULES.update({
    "PC817_4CH": (48, 41, [("box", "black", -12 + 8 * k, 4, 1.2, 7, 5, 2.4) for k in range(4)] + [("box", "green", 0, -15, 6, 40, 9, 12)]
                  + [("box", "blue", -16 + 8 * k, -4, 1, 3, 3, 2) for k in range(5)]),
    "MAX31856": (20, 25, [("box", "black", 0, 2, 0.8, 7, 5, 1.6), ("box", "green", 0, -9, 5, 12, 8, 10)] + header_parts(-8.9, 9, 8, "x")),
    "HCW_P715": (54, 29, [("box", "orange", -10, 0, 5, 14, 14, 10), ("cyl", "cap", 8, 6, 6, 10, 12), ("cyl", "cap", 8, -6, 6, 10, 12),
                          ("box", "green", -24, 0, 6, 8, 20, 12), ("box", "green", 24, 0, 6, 8, 20, 12), ("box", "black", 18, 0, 1.5, 7, 7, 3)]),
    "MCP2515": (40, 28, [("box", "black", -5, 3, 1.5, 10, 7, 3), ("box", "black", 8, 3, 1.5, 10, 7, 3), ("box", "silver", 14, -6, 3, 8, 6, 6)]
                + header_parts(-15, -11, 7, "x") + [("box", "green", -14, 9, 6, 10, 7, 12)]),
})



def socket_row(x, y, n, rows=1, h=8.5, color="header", along="x"):
    """Female 2.54 mm socket strip (or male morpho when h is small): one box per strip."""
    sx = n * PITCH if along == "x" else rows * PITCH
    sy = rows * PITCH if along == "x" else n * PITCH
    return [("box", color, x, y, h / 2, sx, sy, h)]


def morpho(x, y, n):
    """ST morpho: 2 x n male header rows (gold pins up)."""
    p = [("box", "header", x, y, 1.25, n * PITCH, 2 * PITCH, 2.5)]
    for k in range(n):
        for r in (-0.5, 0.5):
            p.append(("box", "gold", x - n * PITCH / 2 + PITCH / 2 + k * PITCH, y + r * PITCH, 5.0, 0.64, 0.64, 6.0))
    return p


NUC_H743 = [  # 133.34 x 70, approximate positions: verify against ST MB1364 drawing
    *morpho(8, -31.0, 35), *morpho(8, 31.0, 35),
    *socket_row(-17, -22.5, 10, h=8.5), *socket_row(-17, 22.5, 10, h=8.5), *socket_row(17, -22.5, 8, h=8.5), *socket_row(17, 22.5, 8, h=8.5),
    ("box", "alu", -63.5, -12, 1.5, 8.0, 6.0, 3.0), ("box", "alu", -63.5, 12, 1.5, 8.0, 6.0, 3.0),            # ST-LINK + USB OTG micro-B (left end)
    ("box", "alu", 56.0, 0, 6.75, 21.0, 16.0, 13.5),                                                            # RJ45 Ethernet (right end)
    ("box", "black", 6, 0, 0.8, 22, 22, 1.6), ("box", "black", -48, 0, 0.8, 8, 8, 1.6),                        # STM32H743 LQFP144, ST-LINK MCU
    ("box", "btn", -30, 14, 2.0, 6, 6, 4), ("box", "red", -30, -14, 2.0, 6, 6, 4),                              # user / reset buttons
    ("box", "green", -40, 6, 0.4, 2.5, 1.5, 0.8), ("box", "red", -40, 0, 0.4, 2.5, 1.5, 0.8), ("box", "orange", -40, -6, 0.4, 2.5, 1.5, 0.8),
]
NUC_G474 = [  # 82.5 x 70 (Nucleo-64), approximate
    *morpho(5, -31.0, 19), *morpho(5, 31.0, 19),
    *socket_row(-26, -20.0, 10, h=8.5), *socket_row(-10, -20.0, 8, h=8.5), *socket_row(-26, 20.0, 8, h=8.5), *socket_row(-10, 20.0, 6, h=8.5),
    ("box", "alu", -39.5, 0, 1.5, 8.0, 6.0, 3.0),                                                                # ST-LINK micro-B
    ("box", "black", 14, 0, 0.8, 12, 12, 1.6), ("box", "black", -30, 0, 0.8, 7, 7, 1.6),                       # STM32G474 LQFP64, ST-LINK MCU
    ("box", "btn", 30, 12, 2.0, 6, 6, 4), ("box", "red", 30, -12, 2.0, 6, 6, 4), ("box", "green", 30, 0, 0.4, 2.5, 1.5, 0.8),
]
PI5 = [  # 85 x 56, approximate
    *socket_row(0, 25.5, 20, rows=2, h=8.5, color="black")[:0], ("box", "header", -8.0, 23.5, 4.25, 50.8, 5.08, 8.5),                            # GPIO header 2x20
    ("box", "alu", 37.5, -20.0, 6.75, 21.0, 16.0, 13.5),                                                        # RJ45
    ("box", "usbblue", 37.5, 0.0, 8.0, 17.3, 13.1, 16.0), ("box", "black", 37.5, 17.0, 8.0, 17.3, 13.1, 16.0),  # USB3 / USB2 stacks
    ("box", "alu", -30.0, -25.5, 1.6, 9.0, 7.5, 3.2), ("box", "alu", -17.0, -25.5, 1.4, 7.0, 6.5, 2.8), ("box", "alu", -5.0, -25.5, 1.4, 7.0, 6.5, 2.8),   # USB-C power, micro-HDMI x2
    ("box", "black", -22.0, 22.0, 1.4, 22, 2.5, 2.8), ("box", "black", -40.0, 6.0, 1.4, 3, 18, 2.8),             # CSI/DSI FPC connectors
    ("box", "black", 8.0, -3.0, 0.8, 15, 15, 1.6), ("box", "alu", 8.0, -3.0, 6.0, 30, 30, 10), ("cyl", "black", 8.0, -3.0, 12.0, 24, 2),                # SoC, active cooler (approx.)
]
MODULES.update({"NUCLEO_H743ZI2": (133.34, 70, NUC_H743, "nuc"), "NUCLEO_G474RE": (82.5, 70, NUC_G474, "nuc"), "RASPBERRY_PI5": (85, 56, PI5, "pigreen")})

# ---------------------------------------------------------------- footprints
def load(lib, name):
    t = open(os.path.join(FP, lib + ".pretty", name + ".kicad_mod")).read()
    ver = re.search(r"\(version (\d+)\)", t).group(1)
    t = re.sub(r"\n\s*\(version \d+\)|\n\s*\(generator[^\n]*", "", t)
    return t, ver


def place(lib, name, ref, x, y, rot=0, value=None):
    t, ver = load(lib, name)
    t = t.replace('(footprint "%s"' % name, '(footprint "%s:%s"\n\t(at %.3f %.3f %d)\n\t(uuid "%s")' % (lib, name, x, y, rot, U(ref)), 1)
    t = t.replace('"REF**"', '"%s"' % ref)
    if value:
        t = re.sub(r'(\(property "Value" )"[^"]*"', lambda m: m.group(1) + '"%s"' % value, t, count=1)
    return t, ver


def module_fp(name, ref, cx, cy, w, d, wrlpath, rot=0):
    rel = os.path.relpath(wrlpath, OUT)
    return ('(footprint "moto-3d:%s"\n\t(layer "F.Cu")\n\t(at %.3f %.3f %d)\n\t(uuid "%s")\n'
            '\t(property "Reference" "%s" (at 0 %.2f 0) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))\n'
            '\t(property "Value" "%s" (at 0 %.2f 0) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))\n'
            '\t(fp_rect (start %.2f %.2f) (end %.2f %.2f) (stroke (width 0.12) (type default)) (fill no) (layer "F.Fab"))\n'
            '\t(attr board_only exclude_from_pos_files exclude_from_bom)\n'
            '\t(model "${KIPRJMOD}/%s" (offset (xyz 0 0 0)) (scale (xyz 0.3937 0.3937 0.3937)) (rotate (xyz 0 0 0)))\n)\n'
            % (name, cx, cy, rot, U(ref), ref, -d / 2 - 1.5, name, d / 2 + 1.5, -w / 2, -d / 2, w / 2, d / 2, rel))


def perf_fp(w, d):
    nx, ny = int((w - 4) // PITCH) + 1, int((d - 4) // PITCH) + 1
    ox, oy = (w - (nx - 1) * PITCH) / 2, (d - (ny - 1) * PITCH) / 2
    o = ['(footprint "moto-3d:PERFBOARD_%dx%d"\n\t(layer "F.Cu")\n\t(at 0 0)\n\t(uuid "%s")\n' % (w, d, U("perf"))]
    o.append('\t(property "Reference" "PB1" (at %.1f -3 0) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))\n' % (w / 2))
    o.append('\t(property "Value" "perfboard %dx%d, 2.54 mm" (at %.1f %.1f 0) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))\n' % (w, d, w / 2, d + 3))
    o.append("\t(attr board_only exclude_from_pos_files exclude_from_bom)\n")
    n = 0
    for i in range(nx):
        for j in range(ny):
            px, py = ox + i * PITCH, oy + j * PITCH
            if (px < 6 or w - px < 6) and (py < 6 or d - py < 6):
                continue
            n += 1
            o.append('\t(pad "%d" thru_hole circle (at %.3f %.3f) (size 1.9 1.9) (drill 1.0) (layers "*.Cu" "*.Mask") (remove_unused_layers no))\n' % (n, px, py))
    for k, (cx, cy) in enumerate(((3.5, 3.5), (w - 3.5, 3.5), (3.5, d - 3.5), (w - 3.5, d - 3.5))):
        o.append('\t(pad "" np_thru_hole circle (at %.2f %.2f) (size 3.2 3.2) (drill 3.2) (layers "*.Cu" "*.Mask"))\n' % (cx, cy))
    o.append(")\n")
    return "".join(o), (ox, oy)


BOARD_MODS = {}


def make(name, W, D, mods, parts, standoffs=True, plain=False):
    BOARD_MODS[name] = mods
    out = os.path.join(HERE, "..", "..", "3d-layout", name)
    global OUT
    OUT = out
    os.makedirs(os.path.join(out, "wrl"), exist_ok=True)
    if plain:
        fps, ver, (ox, oy) = [], "20251024", (0, 0)
    else:
        perf, (ox, oy) = perf_fp(W, D)
        fps, ver = [perf], "20251024"
    g = lambda i, j: (ox + i * PITCH, oy + j * PITCH)
    for mname, ref, cx, cy, rot in mods:
        spec = MODULES[mname]
        w, d, mp = spec[:3]
        fps.append(module_fp(mname, ref, cx, cy, w, d, wrl(mname, w, d, mp, spec[3] if len(spec) > 3 else "pcb"), rot))
    for lib, fpn, ref, (i, j), rot, val in parts:
        x, y = g(i, j)
        t_, v = place(lib, fpn, ref, x, y, rot, val)
        fps.append(t_)
        ver = v
    pcb = ['(kicad_pcb\n\t(version %s)\n\t(generator "pcbnew")\n\t(generator_version "10.0")\n\t(general (thickness 1.6) (legacy_teardrops no))\n\t(paper "A4")\n' % ver]
    pcb.append('\t(layers (0 "F.Cu" signal) (2 "B.Cu" signal) (9 "F.Adhes" user "F.Adhesive") (11 "B.Adhes" user "B.Adhesive") (13 "F.Paste" user) (15 "B.Paste" user) '
               '(5 "F.SilkS" user "F.Silkscreen") (7 "B.SilkS" user "B.Silkscreen") (1 "F.Mask" user) (3 "B.Mask" user) (17 "Dwgs.User" user "User.Drawings") '
               '(19 "Cmts.User" user "User.Comments") (25 "Edge.Cuts" user) (27 "Margin" user) (31 "F.CrtYd" user "F.Courtyard") (29 "B.CrtYd" user "B.Courtyard") '
               '(35 "F.Fab" user) (33 "B.Fab" user))\n\t(setup (pad_to_mask_clearance 0))\n\t(net 0 "")\n')
    pcb.append('\t(gr_rect (start 0 0) (end %d %d) (stroke (width 0.1) (type default)) (fill no) (layer "Edge.Cuts") (uuid "%s"))\n' % (W, D, U(name, "edge")))
    pcb.extend("\t" + f.replace("\n", "\n\t") + "\n" for f in fps)
    pcb.append(")\n")
    open(os.path.join(out, name + ".kicad_pcb"), "w").write("".join(pcb))
    open(os.path.join(out, name + ".kicad_pro"), "w").write('{\n  "meta": {"filename": "%s.kicad_pro", "version": 3}\n}\n' % name)
    print("wrote", os.path.abspath(out))


PH = "Connector_PinHeader_2.54mm"
TB = "TerminalBlock_Phoenix"
TB2 = "TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal"
TB4 = "TerminalBlock_Phoenix_MKDS-1,5-4-5.08_1x04_P5.08mm_Horizontal"
RES = ("Resistor_THT", "R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal")
CAPD = ("Capacitor_THT", "C_Disc_D5.0mm_W2.5mm_P5.00mm")
DO35 = ("Diode_THT", "D_DO-35_SOD27_P7.62mm_Horizontal")


def build():
    # Board A 7x7
    make("board-a", 70, 70,
         [("LM2596HVS", "PS1", 2 + 21.5, 2 + 10.5, 0), ("INA226", "M1", 48 + 10.25, 2 + 9.7, 0), ("MICROSD", "M2", 2 + 21, 26 + 12, 0),
          ("SN65HVD230", "M3", 47 + 5.5, 26 + 13.5, 90), ("SN65HVD230", "M4", 59 + 5.5, 26 + 13.5, 90)],
         [("TerminalBlock_Phoenix", TB2, "J1", (1, 22), 0, "G1"), ("Diode_THT", "D_DO-201AD_P15.24mm_Horizontal", "D1", (8, 21), 0, "1N5822"),
          ("Diode_SMD", "D_SMB", "D2", (8, 24), 0, "SMBJ30CA"), ("Inductor_THT", "L_Radial_D10.0mm_P5.00mm_Fastron_07M", "L1", (15, 22), 0, "10uH"),
          ("Capacitor_THT", "CP_Radial_D13.0mm_P5.00mm", "C1", (22, 23), 0, "470uF"), (*RES[:1], RES[1], "R1", (15, 25), 0, "100k"), (*RES[:1], RES[1], "R2", (15, 26), 0, "22k")])
    # Board B 7x9 (90 x 70)
    make("board-b", 90, 70,
         [("PC817_4CH", "M1", 2 + 24, 2 + 20.5, 0), ("MAX31856", "M2", 54 + 10, 2 + 12.5, 0)],
         [("Connector_JST", "JST_XH_B8B-XH-A_1x08_P2.50mm_Vertical", "J1", (31, 2), 0, "Scale 1B port (JST-XH)"), (TB, TB4, "J2", (3, 20), 0, "12 V taps"),
          (TB, TB4, "J3", (13, 20), 0, "NTC 1-4"), ("Package_DIP", "DIP-14_W7.62mm", "U1", (22, 20), 0, "74HC14"),
          (*DO35[:1], DO35[1], "D1", (22, 24), 0, "1N4148"), (*DO35[:1], DO35[1], "D2", (28, 24), 0, "BZX55C3V3")]
         + [(*RES[:1], RES[1], "R%d" % (k + 1), (26 + (k % 3) * 2, 14 + (k // 3) * 6), 90, "10k") for k in range(6)]
         + [(*CAPD[:1], CAPD[1], "C%d" % (k + 1), (3 + k * 3, 24), 0, "100n") for k in range(5)])
    # C1-IO (60 x 40)
    make("c1-io", 60, 40, [],
         [("Package_DIP", "DIP-14_W7.62mm", "U1", (1, 1), 0, "74AHCT125"), ("Package_DIP", "DIP-16_W7.62mm", "U2", (6, 1), 0, "74HC123"),
          ("Package_DIP", "DIP-4_W7.62mm", "U3", (11, 1), 0, "PC817 IND_L"), ("Package_DIP", "DIP-4_W7.62mm", "U4", (11, 5), 0, "PC817 IND_R"),
          ("Package_TO_SOT_THT", "TO-220-3_Vertical", "Q1", (1, 11), 0, "P-MOSFET ring"), ("Package_TO_SOT_THT", "TO-220-3_Vertical", "Q2", (6, 11), 0, "N-MOSFET immo SET"),
          ("Package_TO_SOT_THT", "TO-220-3_Vertical", "Q3", (11, 11), 0, "N-MOSFET immo RESET"), (TB, TB2, "J1", (16, 1), 0, "ring supply"),
          (TB, TB2, "J2", (16, 7), 0, "starter relay"), (PH, "PinHeader_1x08_P2.54mm_Vertical", "J3", (21, 1), 0, "G4 to C1-IMU")]
         + [(*RES[:1], RES[1], "R%d" % (k + 1), (16 + k * 2, 11), 90, "330") for k in range(2)])
    # vendor boards (modelled by us, approximate)
    make("nucleo-h743zi2", 133.34, 70, [("NUCLEO_H743ZI2", "U1", 133.34 / 2, 35, 0)], [], plain=True)
    make("nucleo-g474re", 82.5, 70, [("NUCLEO_G474RE", "U1", 82.5 / 2, 35, 0)], [], plain=True)
    make("raspberry-pi5", 85, 56, [("RASPBERRY_PI5", "U1", 42.5, 28, 0)], [], plain=True)
    # Pi mezzanine (80 x 60)
    make("pi-mezzanine", 80, 60,
         [("HCW_P715", "PS1", 2 + 27, 1 + 14.5, 0), ("INA226", "M1", 58 + 10.25, 2 + 9.7, 0), ("MCP2515", "M2", 2 + 20, 45, 0)],
         [(TB, TB2, "J1", (24, 20), 0, "P1 12 V")])   # the Pi GPIO socket sits on the underside (not modelled)


if __name__ == "__main__":
    build()
