"""Minimal KiCad schematic writer (format 20250114, readable by KiCad 9 and 10).

It embeds symbols copied from KiCad's own libraries and from ../../kicad-lib, computes pin
positions, and writes wires, junctions, power symbols, labels, notes and hierarchical sheets.
It has no dependencies beyond the Python standard library.
"""
import math
import os
import re
import uuid

KICAD_SYMBOLS = "/Applications/KiCad/KiCad.app/Contents/SharedSupport/symbols"
NS = uuid.UUID("5d0b1c64-9a5e-4d1e-8d57-2b6a7a1f0c11")

PIN_RE = re.compile(
    r'\(pin\s+(\w+)\s+(\w+)\s*\(at\s+([-\d.]+)\s+([-\d.]+)\s+(\d+)\)\s*\(length\s+([\d.]+)\)'
    r'\s*(?:\(hide yes\)\s*)?\(name\s+"([^"]*)".*?\(number\s+"([^"]*)"', re.S)


def uid(*parts):
    return str(uuid.uuid5(NS, "/".join(str(p) for p in parts)))


def fmt(v):
    s = ("%.2f" % v).rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def _block(txt, name):
    for pat in ('(symbol "%s"\n' % name, '(symbol "%s" ' % name):
        i = txt.find(pat)
        if i >= 0:
            break
    else:
        raise KeyError(name)
    d = 0
    for j in range(i, len(txt)):
        if txt[j] == "(":
            d += 1
        elif txt[j] == ")":
            d -= 1
            if d == 0:
                return txt[i:j + 1]
    raise ValueError(name)


class SymLib:
    """Caches lib files; returns flattened symbol text renamed to 'Lib:Name'."""

    def __init__(self, paths):
        self.paths = paths  # nickname -> file
        self.cache = {}
        self.sym = {}

    def _file(self, nick):
        if nick not in self.cache:
            self.cache[nick] = open(self.paths[nick]).read()
        return self.cache[nick]

    def get(self, libid, desc=None):
        if libid in self.sym:
            return self.sym[libid]
        nick, name = libid.split(":", 1)
        txt = self._file(nick)
        blk = _block(txt, name)
        m = re.search(r'\(extends "([^"]+)"\)', blk)
        if m:  # flatten: take the base graphics, keep our own name
            base = m.group(1)
            blk = _block(txt, base)
            blk = blk.replace('(symbol "%s' % base, '(symbol "%s' % name)
        if desc is not None:
            blk = re.sub(r'(\(property "Description"\s*)"[^"]*"', lambda mm: mm.group(1) + q(desc), blk, count=1)
        pins = {}
        for m in PIN_RE.finditer(blk):
            pins[m.group(8)] = dict(x=float(m.group(3)), y=float(m.group(4)), ang=int(m.group(5)),
                                    name=m.group(7), typ=m.group(1))
        units = {}
        for um in re.finditer(r'\(symbol "%s_(\d+)_\d+"' % re.escape(name), blk):
            i0, d = um.start(), 0
            for j in range(i0, len(blk)):
                d += (blk[j] == "(") - (blk[j] == ")")
                if d == 0:
                    break
            for pm in PIN_RE.finditer(blk[i0:j + 1]):
                units.setdefault(int(um.group(1)), set()).add(pm.group(8))
        is_power = "(power" in blk.split("(property", 1)[0]
        embedded = blk.replace('(symbol "%s"' % name, '(symbol "%s"' % libid, 1)
        self.sym[libid] = dict(text=embedded, pins=pins, power=is_power, units=units)
        return self.sym[libid]


class Inst:
    def __init__(self, sch, libid, ref, value, x, y, rot=0, mirror=None, unit=1, footprint="",
                 desc=None, hide_ref=False, ref_at=None, val_at=None, extra=None):
        self.sch, self.libid, self.ref, self.value = sch, libid, ref, value
        self.x, self.y, self.rot, self.mirror, self.unit = x, y, rot, mirror, unit
        self.footprint, self.hide_ref, self.ref_at, self.val_at = footprint, hide_ref, ref_at, val_at
        self.extra = extra or {}
        self.lib = sch.lib.get(libid, desc)
        u = self.lib["units"]
        self.pinset = (u.get(unit, set()) | u.get(0, set())) if u else set(self.lib["pins"])

    def pin(self, num):
        p = self.lib["pins"][str(num)]
        px, py = p["x"], p["y"]
        if self.mirror == "y":
            px = -px
        elif self.mirror == "x":
            py = -py
        a = math.radians(self.rot)
        rx = px * math.cos(a) - py * math.sin(a)
        ry = px * math.sin(a) + py * math.cos(a)
        return (round(self.x + rx, 2), round(self.y - ry, 2))


class Sch:
    def __init__(self, lib, project, root_uuid, path_uuids, title, rev, date, comments, paper="A3"):
        self.lib, self.project = lib, project
        self.path = "/" + "/".join(path_uuids)
        self.title, self.rev, self.date, self.comments, self.paper = title, rev, date, comments, paper
        self.uuid = path_uuids[-1] if path_uuids else root_uuid
        self.insts, self.wires, self.labels, self.globals, self.texts, self.ncs, self.sheets = [], [], [], [], [], [], []
        self.hlabels = []
        self.extra_pins = []   # sheet pins etc. that wires must not touch
        self.pending = {}      # net -> [(stub end point, kind)] : labels deferred until finalize_nets()
        self.junctions = set()
        self.pwr_n = 0
        self.flg_n = 0
        self.libsyms = {}

    # ---------------------------------------------------------------- parts
    def add(self, libid, ref, value, x, y, rot=0, **kw):
        i = Inst(self, libid, ref, value, x, y, rot, **kw)
        self.insts.append(i)
        self.libsyms[libid] = i.lib["text"]
        return i

    def power(self, libid, value, x, y, rot=0):
        self.pwr_n += 1
        i = Inst(self, libid, "#PWR%03d" % self.pwr_n, value, x, y, rot, hide_ref=True)
        self.insts.append(i)
        self.libsyms[libid] = i.lib["text"]
        return i

    def flag(self, x, y, rot=0):
        self.flg_n += 1
        i = Inst(self, "power:PWR_FLAG", "#FLG%03d" % self.flg_n, "PWR_FLAG", x, y, rot, hide_ref=True)
        self.insts.append(i)
        self.libsyms["power:PWR_FLAG"] = i.lib["text"]
        return i

    def wire(self, *pts):
        for a, b in zip(pts, pts[1:]):
            if a != b:
                self.wires.append((a, b))

    def label(self, name, x, y, rot=0, justify="left bottom"):
        self.labels.append((name, x, y, rot, justify))

    def glabel(self, name, x, y, rot=0, shape="bidirectional"):
        self.globals.append((name, x, y, rot, shape))

    # ---------------------------------------------------------------- real wires between the pins of a net
    def _all_pins(self):
        pts = set()
        for i in self.insts:
            for n in i.pinset:
                pts.add(i.pin(n))
        pts.update(self.extra_pins)
        return pts

    @staticmethod
    def _on(seg, p):
        (x1, y1), (x2, y2) = seg
        return min(x1, x2) - 0.005 <= p[0] <= max(x1, x2) + 0.005 and min(y1, y2) - 0.005 <= p[1] <= max(y1, y2) + 0.005

    def _clash(self, new, others, own_pts, foreign_pins):
        """Does the new axis-aligned segment touch/overlap anything it must not connect to?"""
        (ax1, ay1), (ax2, ay2) = new
        horiz = abs(ay1 - ay2) < 0.005
        for o in others:
            (bx1, by1), (bx2, by2) = o
            ohoriz = abs(by1 - by2) < 0.005
            if horiz and ohoriz and abs(ay1 - by1) < 0.005:
                if min(ax1, ax2) - 0.005 <= max(bx1, bx2) and min(bx1, bx2) - 0.005 <= max(ax1, ax2):
                    return True                       # collinear overlap / touch
            elif (not horiz) and (not ohoriz) and abs(ax1 - bx1) < 0.005:
                if min(ay1, ay2) - 0.005 <= max(by1, by2) and min(by1, by2) - 0.005 <= max(ay1, ay2):
                    return True
            else:
                # perpendicular: only a clash if an end of either lies on the other
                for p in ((ax1, ay1), (ax2, ay2)):
                    if self._on(o, p):
                        return True
                for p in ((bx1, by1), (bx2, by2)):
                    if self._on(new, p):
                        return True
        for p in foreign_pins:
            if self._on(new, p):
                return True
        return False

    def finalize_nets(self, skip=()):
        pins_all = self._all_pins()
        wires = list(self.wires)
        done = []
        for net in sorted(self.pending, key=lambda n: -len(self.pending[n])):
            pts = self.pending[net]
            kind = pts[0][1]
            ends = [p for p, _ in pts]
            power = kind == "p"
            routed = None
            if len(ends) > 1 and net not in skip:
                own_pin_pts = set(ends) if power else set()
                for e in ends:
                    for w in self.wires:                     # the stub wire of this point = the wire that ends at e
                        if e in w:
                            own_pin_pts.update(w)
                foreign = [p for p in pins_all if p not in own_pin_pts]
                ys = [e[1] for e in ends]
                xs = sorted({round(e[0] + 2.54 * j * s, 2) for e in ends for j in range(0, 40) for s in (-1, 1)})
                cands = sorted(xs, key=lambda x: sum(abs(x - e[0]) for e in ends) + 0.01 * abs(x))
                others = [w for w in wires if not (w[0] in ends or w[1] in ends)] + [w for w in wires if (w[0] in ends or w[1] in ends) and False]
                stubs = [w for w in wires if (w[0] in ends or w[1] in ends)]
                def try_segs(segs):
                    for sg in segs:
                        if self._clash(sg, [w for w in wires if w not in stubs], own_pin_pts, foreign):
                            return False
                    return True
                for tx in cands[:400]:
                    segs = []
                    for e in ends:
                        if abs(e[0] - tx) > 0.005:
                            segs.append(((e[0], e[1]), (tx, e[1])))
                    if abs(min(ys) - max(ys)) > 0.005:
                        segs.append(((tx, min(ys)), (tx, max(ys))))
                    if segs and try_segs(segs):
                        routed = (tx, segs, "v")
                        break
                if not routed:                       # horizontal bus with vertical drops
                    xs_ = [e[0] for e in ends]
                    ybus = sorted({round(e[1] + 2.54 * j * s_, 2) for e in ends for j in range(0, 60) for s_ in (-1, 1)},
                                  key=lambda y: sum(abs(y - e[1]) for e in ends) + 0.01 * abs(y))
                    for by in ybus[:400]:
                        segs = []
                        for e in ends:
                            if abs(e[1] - by) > 0.005:
                                segs.append(((e[0], e[1]), (e[0], by)))
                        if abs(min(xs_) - max(xs_)) > 0.005:
                            segs.append(((min(xs_), by), (max(xs_), by)))
                        if segs and try_segs(segs):
                            routed = (by, segs, "h")
                            break
            if routed:
                tx, segs, mode = routed
                for sg in segs:
                    self.wires.append(sg)
                    wires.append(sg)
                done.append(net)
                top = (tx, min(e[1] for e in ends)) if mode == "v" else (min(e[0] for e in ends), tx)
                lab_pt = top
                if power:
                    continue
                if kind == "l":
                    self.label(net, lab_pt[0], lab_pt[1], 0, "left bottom")
                else:
                    self.glabel(net, lab_pt[0], lab_pt[1], 0)
            elif power:
                continue
            else:
                for e, k in pts:
                    d = self._dir_of(e)
                    rot = 0 if d >= 0 else 180
                    if k == "l":
                        self.label(net, e[0], e[1], rot, "left bottom" if rot == 0 else "right bottom")
                    else:
                        self.glabel(net, e[0], e[1], rot)
        self.pending = {}
        self.routed_nets = done

    def _dir_of(self, e):
        for a, b in self.wires:
            if b == e and a[1] == e[1]:
                return 1 if e[0] > a[0] else -1
            if a == e and a[1] == b[1]:
                return 1 if e[0] > b[0] else -1
        return 1

    def renumber(self, offset):
        """Give every real part a project-unique reference (letters + number + offset)."""
        for i in self.insts:
            if i.ref.startswith("#"):
                continue
            m = re.match(r"^([A-Za-z]+)(\d+)$", i.ref)
            if m:
                i.ref = m.group(1) + str(int(m.group(2)) + offset)

    def hlabel(self, name, x, y, rot=0, shape="bidirectional"):
        self.hlabels.append((name, x, y, rot, shape))

    def text(self, s, x, y, size=1.27, bold=False):
        self.texts.append((s, x, y, size, bold))

    def nc(self, x, y):
        self.ncs.append((x, y))

    def attach(self, pt, direction, libid, value, length=0.0, flag=False):
        """Power symbol at pt (+ optional stub in `direction`: up/down/left/right)."""
        d = dict(up=(0, -1), down=(0, 1), left=(-1, 0), right=(1, 0))[direction]
        end = (round(pt[0] + d[0] * length, 2), round(pt[1] + d[1] * length, 2))
        if length:
            self.wire(pt, end)
        # symbol graphic points where the pin points: lib pin angle 90 (power +) = graphic up;
        # angle 270 (GND) = graphic down. rot is CCW.
        is_gnd = libid.startswith("power:GND")
        base = "down" if is_gnd else "up"
        order = ["up", "left", "down", "right"]  # CCW 90 each
        rot = ((order.index(direction) - order.index(base)) % 4) * 90
        if flag:
            self.flag(end[0], end[1], rot)
        else:
            self.power(libid, value, end[0], end[1], rot)
        return end

    # ---------------------------------------------------------------- output
    def _junctions(self):
        ends = {}
        for a, b in self.wires:
            for p in (a, b):
                ends[p] = ends.get(p, 0) + 1
        for i in self.insts:
            for n in i.pinset:
                p = i.pin(n)
                ends[p] = ends.get(p, 0) + 1
        j = set(self.junctions)
        for p, c in ends.items():
            if c >= 3 and any(p in w for w in self.wires):
                j.add(p)
        return j

    def _prop(self, name, val, x, y, hide=False, just=None, size=1.27, ang=0):
        eff = "(effects (font (size %s %s))%s%s)" % (
            size, size, " (justify %s)" % just if just else "", " (hide yes)" if hide else "")
        return "\t\t(property %s %s (at %s %s %s) %s)\n" % (q(name), q(val), fmt(x), fmt(y), ang, eff)

    def render(self, root_sheet_paths=None):
        o = []
        o.append("(kicad_sch\n\t(version 20250114)\n\t(generator \"eeschema\")\n\t(generator_version \"9.0\")\n")
        o.append("\t(uuid %s)\n\t(paper %s)\n" % (q(self.uuid), q(self.paper)))
        o.append("\t(title_block\n\t\t(title %s)\n\t\t(date %s)\n\t\t(rev %s)\n" % (q(self.title), q(self.date), q(self.rev)))
        for n, c in enumerate(self.comments, 1):
            o.append("\t\t(comment %d %s)\n" % (n, q(c)))
        o.append("\t)\n\t(lib_symbols\n")
        for k in sorted(self.libsyms):
            o.append("\t\t" + self.libsyms[k] + "\n")
        o.append("\t)\n")
        for a, b in self.wires:
            o.append("\t(wire\n\t\t(pts\n\t\t\t(xy %s %s) (xy %s %s)\n\t\t)\n\t\t(stroke\n\t\t\t(width 0)\n\t\t\t(type default)\n\t\t)\n\t\t(uuid %s)\n\t)\n"
                     % (fmt(a[0]), fmt(a[1]), fmt(b[0]), fmt(b[1]), q(uid(self.uuid, "w", a, b))))
        for p in sorted(self._junctions()):
            o.append("\t(junction\n\t\t(at %s %s)\n\t\t(diameter 0)\n\t\t(color 0 0 0 0)\n\t\t(uuid %s)\n\t)\n"
                     % (fmt(p[0]), fmt(p[1]), q(uid(self.uuid, "j", p))))
        for x, y in self.ncs:
            o.append("\t(no_connect\n\t\t(at %s %s)\n\t\t(uuid %s)\n\t)\n" % (fmt(x), fmt(y), q(uid(self.uuid, "nc", x, y))))
        for n, x, y, rot, just in self.labels:
            o.append("\t(label %s\n\t\t(at %s %s %d)\n\t\t(effects\n\t\t\t(font\n\t\t\t\t(size 1.27 1.27)\n\t\t\t)\n\t\t\t(justify %s)\n\t\t)\n\t\t(uuid %s)\n\t)\n"
                     % (q(n), fmt(x), fmt(y), rot, just, q(uid(self.uuid, "l", n, x, y))))
        for n, x, y, rot, shape in self.globals:
            just = "left" if rot == 0 else "right"
            o.append("\t(global_label %s\n\t\t(shape %s)\n\t\t(at %s %s %d)\n\t\t(fields_autoplaced yes)\n\t\t(effects\n\t\t\t(font\n\t\t\t\t(size 1.27 1.27)\n\t\t\t)\n\t\t\t(justify %s)\n\t\t)\n\t\t(uuid %s)\n"
                     % (q(n), shape, fmt(x), fmt(y), rot, just, q(uid(self.uuid, "g", n, x, y))))
            o.append("\t\t(property \"Intersheetrefs\" \"${INTERSHEET_REFS}\"\n\t\t\t(at %s %s 0)\n\t\t\t(effects\n\t\t\t\t(font\n\t\t\t\t\t(size 1.27 1.27)\n\t\t\t\t)\n\t\t\t\t(justify %s)\n\t\t\t\t(hide yes)\n\t\t\t)\n\t\t)\n\t)\n"
                     % (fmt(x), fmt(y), just))
        for n, x, y, rot, shape in self.hlabels:
            just = "left" if rot == 0 else "right"
            o.append("\t(hierarchical_label %s\n\t\t(shape %s)\n\t\t(at %s %s %d)\n\t\t(effects\n\t\t\t(font\n\t\t\t\t(size 1.27 1.27)\n\t\t\t)\n\t\t\t(justify %s)\n\t\t)\n\t\t(uuid %s)\n\t)\n"
                     % (q(n), shape, fmt(x), fmt(y), rot, just, q(uid(self.uuid, "h", n, x, y))))
        for s, x, y, size, bold in self.texts:
            o.append("\t(text %s\n\t\t(exclude_from_sim no)\n\t\t(at %s %s 0)\n\t\t(effects\n\t\t\t(font\n\t\t\t\t(size %s %s)%s\n\t\t\t)\n\t\t\t(justify left top)\n\t\t)\n\t\t(uuid %s)\n\t)\n"
                     % (q(s).replace("\n", "\\n"), fmt(x), fmt(y), size, size, "\n\t\t\t\t(bold yes)" if bold else "", q(uid(self.uuid, "t", x, y, s[:20]))))
        for i in self.insts:
            pw = i.lib["power"]
            o.append("\t(symbol\n\t\t(lib_id %s)\n\t\t(at %s %s %d)\n" % (q(i.libid), fmt(i.x), fmt(i.y), i.rot))
            if i.mirror:
                o.append("\t\t(mirror %s)\n" % i.mirror)
            o.append("\t\t(unit %d)\n\t\t(exclude_from_sim no)\n\t\t(in_bom %s)\n\t\t(on_board %s)\n\t\t(dnp %s)\n\t\t(uuid %s)\n"
                     % (i.unit, "no" if pw else "yes", "no" if pw else "yes",
                        "yes" if i.extra.get("dnp") else "no", q(uid(self.uuid, "s", i.ref, i.unit))))
            ys = {i.pin(n)[1] for n in i.pinset}
            horiz = len(i.pinset) == 2 and len(ys) == 1
            pang = 90 if i.rot in (90, 270) else 0
            rx, ry = i.ref_at or ((i.x, i.y - 3.8) if horiz else (i.x + 2.6, i.y - 1.4))
            vx, vy = i.val_at or ((i.x, i.y + 3.8) if horiz else (i.x + 2.6, i.y + 1.4))
            just = None if horiz else "left"
            if pw:
                o.append(self._prop("Reference", i.ref, i.x, i.y, hide=True))
                base = (0, 1) if i.libid.startswith("power:GND") else (0, -1)   # graphic direction at rot 0 (screen)
                ca, sa = math.cos(math.radians(i.rot)), math.sin(math.radians(i.rot))
                gx, gy = base[0] * ca + base[1] * sa, -base[0] * sa + base[1] * ca   # rotate CCW on screen (y down)
                tx, ty = i.x + round(gx) * 4.2, i.y + round(gy) * 4.2
                o.append(self._prop("Value", i.value, tx, ty, hide=(i.libid == "power:PWR_FLAG"), ang=pang))
            else:
                o.append(self._prop("Reference", i.ref, rx, ry, hide=i.hide_ref, just=just, ang=pang))
                o.append(self._prop("Value", i.value, vx, vy, just=just, ang=pang))
            o.append(self._prop("Footprint", i.footprint, i.x, i.y, hide=True))
            o.append(self._prop("Datasheet", "~", i.x, i.y, hide=True))
            for k, v in i.extra.items():
                if k not in ("dnp",):
                    o.append(self._prop(k, v, i.x, i.y, hide=True))
            for n in sorted(i.pinset):
                o.append("\t\t(pin %s\n\t\t\t(uuid %s)\n\t\t)\n" % (q(n), q(uid(self.uuid, "p", i.ref, i.unit, n))))
            o.append("\t\t(instances\n\t\t\t(project %s\n\t\t\t\t(path %s\n\t\t\t\t\t(reference %s)\n\t\t\t\t\t(unit %d)\n\t\t\t\t)\n\t\t\t)\n\t\t)\n\t)\n"
                     % (q(self.project), q(self.path), q(i.ref), i.unit))
        for sh in self.sheets:
            name, fname, x, y, w, h, page = sh[:7]
            spins = sh[7] if len(sh) > 7 else []
            o.append("\t(sheet\n\t\t(at %s %s)\n\t\t(size %s %s)\n\t\t(exclude_from_sim no)\n\t\t(in_bom yes)\n\t\t(on_board yes)\n\t\t(dnp no)\n\t\t(fields_autoplaced yes)\n"
                     "\t\t(stroke\n\t\t\t(width 0.1524)\n\t\t\t(type solid)\n\t\t)\n\t\t(fill\n\t\t\t(color 0 0 0 0.0000)\n\t\t)\n\t\t(uuid %s)\n"
                     % (fmt(x), fmt(y), fmt(w), fmt(h), q(uid("sheet", name))))
            o.append("\t\t(property \"Sheetname\" %s\n\t\t\t(at %s %s 0)\n\t\t\t(effects\n\t\t\t\t(font\n\t\t\t\t\t(size 1.27 1.27)\n\t\t\t\t)\n\t\t\t\t(justify left bottom)\n\t\t\t)\n\t\t)\n"
                     % (q(name), fmt(x), fmt(y - 0.7)))
            o.append("\t\t(property \"Sheetfile\" %s\n\t\t\t(at %s %s 0)\n\t\t\t(effects\n\t\t\t\t(font\n\t\t\t\t\t(size 1.27 1.27)\n\t\t\t\t)\n\t\t\t\t(justify left top)\n\t\t\t)\n\t\t)\n"
                     % (q(fname), fmt(x), fmt(y + h + 0.7)))
            for pn, sd, k in spins:
                px = x if sd == "left" else x + w
                py = round(y + 2.54 * (k + 1), 2)
                o.append("\t\t(pin %s bidirectional\n\t\t\t(at %s %s %d)\n\t\t\t(effects\n\t\t\t\t(font\n\t\t\t\t\t(size 1.27 1.27)\n\t\t\t\t)\n\t\t\t\t(justify %s)\n\t\t\t)\n\t\t\t(uuid %s)\n\t\t)\n"
                         % (q(pn), fmt(px), fmt(py), 180 if sd == "left" else 0, "left" if sd == "left" else "right", q(uid("sp", name, pn))))
            o.append("\t\t(instances\n\t\t\t(project %s\n\t\t\t\t(path %s\n\t\t\t\t\t(page %s)\n\t\t\t\t)\n\t\t\t)\n\t\t)\n\t)\n" % (q(self.project), q(self.path), q(page)))
        if not self.path.count("/") > 1:
            o.append("\t(sheet_instances\n\t\t(path \"/\"\n\t\t\t(page \"1\")\n\t\t)\n\t)\n")
        o.append("\t(embedded_fonts no)\n)\n")
        return "".join(o)
