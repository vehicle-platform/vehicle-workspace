#!/usr/bin/env python3
"""Assembled 3D models: enclosures with the boards inside, and the whole system (KiCad PCBs that only carry 3D models).

Needs the per-board models of gen_pcb.py (STEP files exported with kicad-cli). Run:  python3 gen_assembly.py
Outputs in models/3d-layout/assembly/<name>/<name>.kicad_pcb (+ .step/.glb/.png via the shell steps in the README).
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_pcb as G   # noqa: E402

G.COLORS.update(standoff=(0.85, 0.65, 0.20), box=(0.55, 0.62, 0.70), terminal=(0.10, 0.55, 0.20), mod=(0.10, 0.30, 0.65), red=(0.8, 0.1, 0.1), gold=(0.9, 0.75, 0.2))
K = "/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli"
L3 = os.path.abspath(os.path.join(G.HERE, "..", "..", "3d-layout"))
ASM = os.path.join(L3, "assembly")
HEAD = ('(kicad_pcb\n\t(version 20251024)\n\t(generator "pcbnew")\n\t(generator_version "10.0")\n\t(general (thickness 1.6) (legacy_teardrops no))\n\t(paper "A3")\n'
        '\t(layers (0 "F.Cu" signal) (2 "B.Cu" signal) (13 "F.Paste" user) (15 "B.Paste" user) (5 "F.SilkS" user "F.Silkscreen") (7 "B.SilkS" user "B.Silkscreen") '
        '(1 "F.Mask" user) (3 "B.Mask" user) (25 "Edge.Cuts" user) (31 "F.CrtYd" user "F.Courtyard") (35 "F.Fab" user))\n\t(setup (pad_to_mask_clearance 0))\n\t(net 0 "")\n')


def sh(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.returncode


def export_board(name):
    d = os.path.join(L3, name)
    sh([K, "pcb", "export", "step", "--subst-models", "--force", "--user-origin", "0x0mm", "-o", os.path.join(d, name + ".step"), os.path.join(d, name + ".kicad_pcb")])
    return os.path.join(d, name + ".step")


# ---------------------------------------------------------------- generated models (VRML, mm)
def wrl_raw(path, nodes):
    open(path, "w").write("#VRML V2.0 utf8\n" + "".join(nodes))


def vbox(c, x, y, z, sx, sy, sz, transp=0.0):
    r, g, b = G.COLORS[c]
    return ("Transform { translation %.2f %.2f %.2f children Shape { appearance Appearance { material Material { diffuseColor %.2f %.2f %.2f transparency %.2f } } "
            "geometry Box { size %.2f %.2f %.2f } } }\n" % (x, y, z, r, g, b, transp, sx, sy, sz))


def vcyl(c, x, y, z, dia, h, axis="z"):
    r, g, b = G.COLORS[c]
    rot = {"z": "rotation 1 0 0 1.5708", "y": "", "x": "rotation 0 0 1 1.5708"}[axis]
    return ("Transform { translation %.2f %.2f %.2f %s children Shape { appearance Appearance { material Material { diffuseColor %.2f %.2f %.2f } } "
            "geometry Cylinder { radius %.2f height %.2f } } }\n" % (x, y, z, rot, r, g, b, dia / 2, h))


def make_models():
    os.makedirs(os.path.join(ASM, "wrl"), exist_ok=True)
    w = lambda n: os.path.join(ASM, "wrl", n + ".wrl")
    for h in (6, 8, 20):   # brass standoffs
        wrl_raw(w("standoff%d" % h), [vcyl("standoff", 0, 0, h / 2, 5.5, h)])
    wrl_raw(w("gland"), [vcyl("black", 0, -7, 0, 12.5, 14, "y"), vcyl("black", 0, 2, 0, 18, 6, "y")])
    for name, W, D, H in (("shell170", 170, 120, 55), ("shell70", 70, 60, 35)):
        t = 2.0
        wrl_raw(w(name), [vbox("box", 0, 0, t / 2, W, D, t, 0.0), vbox("box", 0, D / 2 - t / 2, H / 2, W, t, H, 0.7), vbox("box", 0, -D / 2 + t / 2, H / 2, W, t, H, 0.7),
                          vbox("box", W / 2 - t / 2, 0, H / 2, t, D, H, 0.7), vbox("box", -W / 2 + t / 2, 0, H / 2, t, D, H, 0.7)])
    for nm in ("ESP32S3_DEVKIT",):
        pass
    G.MODULES["MPU6500"] = (15, 25, [("box", "black", 0, 2, 0.6, 4, 4, 1.2)] + G.header_parts(-6.35, -9.5, 8, "y"))
    return w


OFF = (0.0, 0.0)
PFX = ""
# Raspberry Pi Ltd official STEP (MIT licence, 77 MB): kept out of git, local only. Set USE_OFFICIAL_PI=1 to use it (slow: minutes per render).
_OP = os.path.join(os.path.abspath(os.path.join(G.HERE, "..", "..", "..", "..", "..", "..")), "local", "refs-rpi", "x", "rpi-5b_no_graphics.step")
OFFICIAL_PI = _OP if os.path.exists(_OP) else None
TXT = []   # (text, x, y) silkscreen labels of the system board


def mfp(ref, x, y, path, z=0.0, rot=0, scale=1.0, rotate_model=0):
    rel = os.path.relpath(path, OUTDIR)
    ref, x, y = PFX + ref, x + OFF[0], y + OFF[1]
    return ('(footprint "moto-3d:%s"\n\t(layer "F.Cu")\n\t(at %.3f %.3f %d)\n\t(uuid "%s")\n\t(property "Reference" "%s" (at 0 0 0) (layer "F.SilkS") hide (effects (font (size 1 1) (thickness 0.15))))\n'
            '\t(attr board_only exclude_from_pos_files exclude_from_bom)\n\t(model "${KIPRJMOD}/%s" (offset (xyz 0 0 %.2f)) (scale (xyz %.4f %.4f %.4f)) (rotate (xyz 0 0 %d)))\n)\n'
            % (ref, x, y, rot, G.U("asm", OUTDIR, ref), ref, rel, z, scale, scale, scale, rotate_model))


def write_pcb(name, W, D, fps):
    global OUTDIR
    d = os.path.join(ASM, name)
    os.makedirs(d, exist_ok=True)
    OUTDIR = d
    body = HEAD + '\t(gr_rect (start 0 0) (end %d %d) (stroke (width 0.1) (type default)) (fill no) (layer "Edge.Cuts") (uuid "%s"))\n' % (W, D, G.U(name, "e"))
    return d, body


OUTDIR = ASM
MM = 0.3937   # VRML scale used by KiCad for mm values


NAMES_TOP = ["ADXL345 engine", "ADXL345 swingarm", "K-type EGT probe", "MLX90614", "BME280", "ACS758 battery current", "LJ12A3 front wheel", "LJ12A3 rear wheel", "NTC 1", "NTC 2", "NTC 3"]
NAMES_RIGHT = ["radar L", "radar R", "LED ring L", "LED ring R", "mirror LED", "indicator tap L", "indicator tap R", "starter relay", "PN532 NFC"]


def build():
    w = make_models()
    G.build()
    steps = {b: export_board(b) for b in ("board-a", "board-b", "c1-io", "pi-mezzanine")}
    wrlp = lambda n: os.path.join(G.HERE, "..", "..", "3d-layout", "ignore", n)
    asm = {}

    def collect(name, W, D, builder, x0=0, y0=0):
        global OUTDIR
        OUTDIR = os.path.join(ASM, name)
        os.makedirs(OUTDIR, exist_ok=True)
        fps = builder()
        body = HEAD + '\t(gr_rect (start %d %d) (end %d %d) (stroke (width 0.1) (type default)) (fill no) (layer "Edge.Cuts") (uuid "%s"))\n' % (x0, y0, W, D, G.U(name, "e"))
        body += "".join("\t" + f.replace("\n", "\n\t") + "\n" for f in fps)
        if name == "system":
            for s_, x_, y_ in TXT + [("MAIN BOX: H743 + Board A + Board B", 5, -4), ("SAFETY BOX: G474 + C1-IO", 205, -4), ("Pi 5 BOX", 5, 146), ("C1-IMU BOX", 205, 146), ("C2 BOX", 295, 146)]:
                body += '\t(gr_text "%s" (at %.1f %.1f 0) (layer "F.SilkS") (uuid "%s") (effects (font (size 3.5 3.5) (thickness 0.5)) (justify left)))\n' % (s_, x_, y_, G.U("txt", s_, x_, y_))
        body += ")\n"
        open(os.path.join(OUTDIR, name + ".kicad_pcb"), "w").write(body)
        open(os.path.join(OUTDIR, name + ".kicad_pro"), "w").write('{\n  "meta": {"filename": "%s.kicad_pro", "version": 3}\n}\n' % name)

    def vendor(model, W, D, base):
        spec = G.MODULES[model]
        return G.wrl(model, spec[0], spec[1], spec[2], base)   # writes into G.OUT/wrl: set below

    def glands(xs, y0=0):
        return [mfp("GL%d" % i, x, y0, w("gland"), 22, 0, MM) for i, x in enumerate(xs)]

    # ---- helper: write vendor wrl into the assembly wrl folder
    def vw(model, base):
        spec = G.MODULES[model]
        G.OUT = ASM
        return G.wrl(model, spec[0], spec[1], spec[2], base)

    nuc_h = vw("NUCLEO_H743ZI2", "nuc")
    nuc_g = vw("NUCLEO_G474RE", "nuc")
    pi = vw("RASPBERRY_PI5", "pigreen")
    mpu = vw("MPU6500", "pcb")

    import gen_sensors as S0
    S_dlc = S0.write_sensor_wrls(ASM)["dlc"]
    wrlf = lambda m, base: (setattr(G, "OUT", ASM), G.wrl(m, G.MODULES[m][0], G.MODULES[m][1], G.MODULES[m][2], base))[1]

    def board_mods(board, ox, oy, z):
        out = []
        for mname, ref, cx, cy, rot in G.BOARD_MODS[board]:
            out.append(mfp("%s_%s_%s" % (board, mname, ref), ox + cx, oy + cy, os.path.join(L3, board, "wrl", mname + ".wrl"), z, rot, MM))
        return out

    def main_box():
        f = [mfp("BOX", 85, 60, w("shell170"), 0, 0, MM), mfp("NUC", 6 + 66.67, 8 + 35, nuc_h, 8, 0, MM)]
        for i, (x, y) in enumerate(((10, 12), (133, 12), (10, 74), (133, 74))):
            f.append(mfp("SO%d" % i, x, y, w("standoff8"), 0, 0, MM))
        for tag, ox in (("A", 6), ("B", 76)):
            ww = 70 if tag == "A" else 90
            for i, (dx, dy) in enumerate(((3.5, 3.5), (ww - 3.5, 3.5), (3.5, 66.5), (ww - 3.5, 66.5))):
                f.append(mfp("C%s%d" % (tag, i), ox + dx, 8 + dy, w("standoff20"), 9.6, 0, MM))
        f.append(mfp("BOARDA", 6, 8, steps["board-a"], 29.6))
        f.append(mfp("BOARDB", 76, 8, steps["board-b"], 29.6))
        f += board_mods("board-a", 6, 8, 29.6) + board_mods("board-b", 76, 8, 29.6)
        return f + glands([30, 55, 80, 105, 130, 155])

    def safety_box():
        f = [mfp("BOX", 85, 60, w("shell170"), 0, 0, MM), mfp("NUC", 8 + 41.25, 8 + 35, nuc_g, 8, 0, MM)]
        for i, (x, y) in enumerate(((12, 12), (86, 12), (12, 74), (86, 74))):
            f.append(mfp("SO%d" % i, x, y, w("standoff8"), 0, 0, MM))
        for i, (dx, dy) in enumerate(((3.5, 3.5), (56.5, 3.5), (3.5, 36.5), (56.5, 36.5))):
            f.append(mfp("SC%d" % i, 98 + dx, 8 + dy, w("standoff8"), 0, 0, MM))
        f.append(mfp("C1IO", 98, 8, steps["c1-io"], 8))
        return f + glands([30, 55, 80, 105, 130, 155])

    def pi_box():
        f = [mfp("BOX", 85, 60, w("shell170"), 0, 0, MM)]
        if OFFICIAL_PI and os.environ.get("USE_OFFICIAL_PI"):
            f.append(mfp("PI", 8, 8 + 56, OFFICIAL_PI, 6))      # official model: origin = lower-left corner, y up
        else:
            f.append(mfp("PI", 8 + 42.5, 8 + 28, pi, 6, 0, MM))
        for i, (dx, dy) in enumerate(((3.5, 3.5), (61.5, 3.5), (3.5, 52.5), (61.5, 52.5))):
            f.append(mfp("SO%d" % i, 8 + dx, 8 + dy, w("standoff6"), 0, 0, MM))
            f.append(mfp("CO%d" % i, 8 + dx, 8 + dy, w("standoff20"), 7.6, 0, MM))
        f.append(mfp("MEZZ", 10.5, 6, steps["pi-mezzanine"], 26))
        f += board_mods("pi-mezzanine", 10.5, 6, 26)
        return f + glands([30, 55, 80, 105])

    def imu_box():
        f = [mfp("BOX", 35, 30, w("shell70"), 0, 0, MM), mfp("MPU", 35, 30, mpu, 6, 0, MM)]
        for i, (x, y) in enumerate(((12, 12), (58, 12), (12, 48), (58, 48))):
            f.append(mfp("SO%d" % i, x, y, w("standoff6"), 0, 0, MM))
        return f + glands([35], 0)

    if os.environ.get("ONLY_PI"):                 # quick path for the official (heavy) Raspberry Pi model: pi-box only
        collect("pi-box", 170, 120, pi_box)
        p = os.path.join(ASM, "pi-box", "pi-box.kicad_pcb")
        sh([K, "pcb", "render", "-o", os.path.join(L3, "previews", "asm-pi-box-official.png"), "--side", "top", "--width", "1400", "--height", "900", "--quality", "basic",
            "--perspective", "--zoom", "0.8", "--rotate", "-50,0,25", p])
        print("pi-box (official model) done")
        return
    collect("main-box", 170, 120, main_box)
    collect("safety-box", 170, 120, safety_box)
    collect("pi-box", 170, 120, pi_box)
    collect("imu-box", 70, 60, imu_box)
    names = {n: os.path.join(ASM, n, n + ".kicad_pcb") for n in ("main-box", "safety-box", "pi-box", "imu-box")}
    for n, p in names.items():
        d = os.path.dirname(p)
        sh([K, "pcb", "export", "step", "--subst-models", "--force", "--user-origin", "0x0mm", "-o", os.path.join(d, n + ".step"), p])
        sh([K, "pcb", "export", "glb", "--subst-models", "--force", "--user-origin", "0x0mm", "-o", os.path.join(d, n + ".glb"), p])
    # ---- whole system (exploded floor plan; positions are NOT bike positions, Q-034)
    def system():
        global OUTDIR
        global OFF, PFX
        f = []
        for pfx, fn, x, y in (("MAIN_", main_box, 0, 0), ("SAF_", safety_box, 200, 0), ("PI_", pi_box, 0, 150), ("IMU1_", imu_box, 200, 150), ("IMU2_", imu_box, 290, 150)):
            OFF, PFX = (x, y), pfx
            f += fn()
        OFF, PFX = (0.0, 0.0), ""
        import gen_sensors as S
        swrl = S.write_sensor_wrls(os.path.join(ASM))
        cabs = []
        sensors_fp = []
        # (sensor, x, y, rot, cable colour, path of waypoints ending at the box wall)
        main_g = [30, 55, 80, 105, 130, 155]
        rowy = -55
        plan = [("adxl345", 14, "shield"), ("adxl345", 42, "shield"), ("probe", 80, "shield"), ("mlx90614", 112, "shield"), ("bme280", 134, "shield"),
                ("acs758", 164, "cabred"), ("lj12a3", 214, "shield"), ("lj12a3", 214, "shield"), ("ntc", 250, "cabblue"), ("ntc", 262, "cabblue"), ("ntc", 274, "cabblue")]
        xs = [14, 42, 80, 112, 134, 164, 196, 240, 262, 276, 290]
        for k, ((n, _x, col), x) in enumerate(zip(plan, xs)):
            y = rowy - (14 if k in (7, 9) else 0)
            sensors_fp.append(mfp("S%d" % k, x, y, swrl[n], 0, 0, MM))
            TXT.append((NAMES_TOP[k], x - 6, y - 12 - (10 if k % 2 else 0)))
            gx = main_g[k % 6]
            lane = -16 - 3.0 * k
            cabs += S.tubes(None, col, [(x, y + 6), (x, lane), (gx, lane), (gx, 3)], 6 + (k % 3))
        extra = [("spark", 14, "cabred", "Spark-lead pickup"), ("vl53l1x", 60, "shield", "VL53L1X #1"), ("vl53l1x", 95, "shield", "VL53L1X #2"), ("as5600", 130, "shield", "AS5600 + sprocket magnet"),
                 ("sump", 250, "cabblue", "Sump oil NTC (drain plug)"), ("ntc", 290, "cabblue", "Radiator / hose NTC")]
        for k, (n, x, col, label) in enumerate(extra):
            y = -118
            sensors_fp.append(mfp("X%d" % k, x, y, swrl[n], 0, 0, MM))
            TXT.append((label, x - 10, y - 18))
            gx = main_g[(k + 2) % 6]
            lane = -70 - 3.0 * k
            cabs += S.tubes(None, col, [(x + 10, y + 8), (x + 10, lane), (gx + 4, lane), (gx + 4, 3)], 5 + (k % 3))
        for k, (x, name_) in enumerate(((330, "TPMS front (BLE, no wire)"), (365, "TPMS rear (BLE, no wire)"))):
            sensors_fp.append(mfp("T%d" % k, x, -118, swrl["tpms"], 0, 0, MM))
            TXT.append((name_, x - 12, -140))
        sensors_fp.append(mfp("BUNG", 200, -118, swrl["bung"], 0, 0, MM))
        TXT.append(("EGT weld-in bung (M6)", 188, -140))
        opts = [("dt2", 14, "Deutsch DT 2-pin (G1/G3/P1)"), ("dt8", 50, "Deutsch DT 8-pin (G4)"), ("ferrite", 100, "snap-on ferrite (5-7 mm)"), ("pressure", 140, "oil / brake pressure (optional)"),
                ("pot", 205, "suspension pot (Q-010, optional)"), ("ws2812strip", 290, "WS2812B strip (shift light, optional)"), ("canhat", 360, "CAN HAT (alternative to MCP2515)"),
                ("aihat", 440, "Raspberry Pi AI HAT+ (optional)")]
        for k, (n, x, label) in enumerate(opts):
            sensors_fp.append(mfp("O%d" % k, x, -190, swrl[n], 0, 0, MM))
            TXT.append((label + " [approx. model]", x - 14, -212))
        # DLC at the left of the main box
        sensors_fp.append(mfp("DLC", -60, 40, swrl["dlc"], 0, 0, MM))
        TXT.append(("DLC (J1962)", -85, 25))
        cabs += S.tubes(None, "shield", [(-40, 40), (-3, 40)], 7)
        # safety side: loom items right of the safety box (x 395..470), cables to the right wall (x = 370)
        right = [("radar", 400, 15, "shield"), ("radar", 400, 45, "shield"), ("ring", 450, 20, "cabblue"), ("ring", 450, 65, "cabblue"), ("ledmirror", 405, 80, "cabred"),
                 ("tap", 405, 100, "cabred"), ("tap", 405, 118, "cabred"), ("relay", 450, 100, "cabred"), ("pn532", 440, 160, "shield")]
        for k, (n, x, y, col) in enumerate(right):
            sensors_fp.append(mfp("R%d" % k, x, y, swrl[n], 0, 0, MM))
            TXT.append((NAMES_RIGHT[k], x - 14, y + 14))
            wy = 12 + 12 * k
            cabs += S.tubes(None, col, [(x - 14, y), (382 + 2.5 * k, y), (382 + 2.5 * k, wy), (373, wy)], 5 + (k % 3))
        # Pi side: camera + microphone below the Pi box, cables up to its bottom wall
        for k, (n, x, col) in enumerate((("camera", 60, "shield"), ("mic", 110, "shield"))):
            sensors_fp.append(mfp("P%d" % k, x, 300, swrl[n], 0, 0, MM))
            TXT.append((("Pi Camera 3", "INMP441 engine mic")[k], x - 14, 318))
            cabs += S.tubes(None, col, [(x, 290), (x, 270)], 6)
        # cable runs between the boxes
        def cable(color, pts, z=8, r=1.3):
            cabs.extend(S.tubes(None, color, pts, z, r))
        cable("cabred", [(170, 70), (190, 70), (190, 60), (200, 60)], 10)      # C1 5 V / 12 V branch to the safety box
        cable("standoff", [(170, 30), (200, 30)], 14)                          # G3 platform CAN
        cable("standoff", [(85, 120), (85, 150)], 14)                          # G3 to the Pi box
        cable("cabred", [(60, 120), (60, 150)], 8)                             # P1 12 V to the Pi box
        cable("gold", [(285, 120), (285, 150), (235, 150)], 8)                 # G4 to C1-IMU (shielded)
        cable("gold", [(170, 100), (325, 100), (325, 150)], 10)                # G5 to C2 (shielded)
        wrl_raw(os.path.join(OUTDIR, "cables.wrl"), [vbox(c[1], c[2], c[3], c[4], c[5], c[6], c[7]) for c in cabs])
        f.append(mfp("CABLES", 0, 0, os.path.join(OUTDIR, "cables.wrl"), 0, 0, MM))
        return f + sensors_fp
    collect("system", 540, 350, system, -110, -230)
    sp = os.path.join(ASM, "system", "system.kicad_pcb")
    sh([K, "pcb", "export", "glb", "--subst-models", "--force", "--user-origin", "0x0mm", "-o", os.path.join(ASM, "system", "system.glb"), sp])
    for n, p in list(names.items()) + [("system", sp)]:
        sh([K, "pcb", "render", "-o", os.path.join(L3, "previews", "asm-%s.png" % n), "--side", "top", "--width", "1400", "--height", "900", "--quality", "basic", "--perspective",
            "--zoom", "0.8" if n != "system" else "1.0", "--rotate", "-50,0,25", p])
    import upgrade_all

    upgrade_all.main()
    print("done")


if __name__ == "__main__":
    build()
