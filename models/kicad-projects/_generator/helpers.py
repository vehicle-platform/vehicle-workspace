"""Layout helpers shared by sheets S2-S5: label-based module wiring and a column placer."""
import os

from kicad_sch import Inst, q

def g(v):
    return round(round(v / 1.27) * 1.27, 2)


V = dict(up=(0, -1), down=(0, 1), left=(-1, 0), right=(1, 0))
P12, P5, P3, GND, GNDA = "power:+12V", "power:+5V", "power:+3V3", "power:GND", "power:GNDA"


# ------------------------------------------------------------------ block symbols (project library)
def block_lib_text(blocks):
    """blocks: name -> (ref_prefix, [(pin_text, net[, "R"])...], width). Pins are on the left unless marked "R"."""
    o = ["(kicad_symbol_lib\n\t(version 20231120)\n\t(generator \"vehicle_platform_gen\")\n\t(generator_version \"8.0\")\n"]
    for name, (pref, items, w) in blocks.items():
        nl = sum(1 for it in items if len(it) < 3)
        nr = sum(1 for it in items if len(it) == 3)
        n = max(nl, nr)
        hh = n * 2.54 / 2 + 2.54
        o.append('\t(symbol %s\n\t\t(exclude_from_sim no)\n\t\t(in_bom no)\n\t\t(on_board no)\n' % q(name))
        o.append('\t\t(property "Reference" %s (at 0 %s 0) (effects (font (size 1.27 1.27))))\n' % (q(pref), hh + 2.0))
        o.append('\t\t(property "Value" %s (at 0 %s 0) (effects (font (size 1.27 1.27))))\n' % (q(name), -hh - 2.0))
        o.append('\t\t(property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))\n')
        o.append('\t\t(property "Datasheet" "" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))\n')
        o.append('\t\t(property "Description" "Signal-level block drawn from the pin plan proposal; not a physical part." (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))\n')
        o.append('\t\t(symbol %s\n\t\t\t(rectangle (start %s %s) (end %s %s) (stroke (width 0.254) (type default)) (fill (type background)))\n\t\t)\n'
                 % (q(name + "_0_1"), -w / 2, hh, w / 2, -hh))
        o.append('\t\t(symbol %s\n' % q(name + "_1_1"))
        kl = kr = 0
        for k, it in enumerate(items):
            right = len(it) == 3
            idx = kr if right else kl
            y = round(hh - 2.54 - idx * 2.54, 2)
            if right:
                kr += 1
            else:
                kl += 1
            x, ang = (w / 2 + 2.54, 180) if right else (-w / 2 - 2.54, 0)
            o.append('\t\t\t(pin passive line (at %s %s %d) (length 2.54) (name %s (effects (font (size 1.0 1.0)))) (number %s (effects (font (size 1.0 1.0)))))\n'
                     % (x, y, ang, q(it[0]), q(str(k + 1))))
        o.append("\t\t)\n\t)\n")
    o.append(")\n")
    return "".join(o)


# ------------------------------------------------------------------ net attachment
def netpin(s, pt, net, d):
    """Connect pin point `pt` (stub direction d) to a net: power symbol, local (~) or global label."""
    if net in ("GND", "AGND"):
        s.attach(pt, d, GNDA if net == "AGND" else GND, net, 0)
        return
    if net.startswith("+"):
        lib = P5 if net.startswith("+5V") else P3 if net.startswith("+3V3") else P12
        s.attach(pt, d, lib, net, 0)
        return
    v = V[d]
    e = (round(pt[0] + v[0] * 2.54, 2), round(pt[1] + v[1] * 2.54, 2))
    s.wire(pt, e)
    if d in ("up", "down"):
        e2 = (round(e[0] + 2.54, 2), e[1])
        s.wire(e, e2)
        e, d = e2, "right"
    s.pending.setdefault(net[1:] if net.startswith("~") else net, []).append((e, "l" if net.startswith("~") else "g"))


def side(i, num):
    p = i.pin(num)
    if p[0] < i.x - 0.1:
        return "left"
    if p[0] > i.x + 0.1:
        return "right"
    return "up" if p[1] < i.y else "down"


def extents(lib, pinset):
    ys = [lib["pins"][n]["y"] for n in pinset] or [0]
    return max(ys), min(ys)


class Col:
    """Vertical stack of parts: each placed below the previous one; wraps to the next column."""

    def __init__(self, s, x, y0, ymax, dx=95.0, gap=8.0):
        self.s, self.x, self.y0, self.y, self.ymax, self.dx, self.gap = s, x, y0, y0, ymax, dx, gap

    def _fit(self, height):
        if self.y + height > self.ymax:
            self.x += self.dx
            self.y = self.y0

    def put(self, libid, ref, value, pins, unit=1, rot=0, mirror=None, desc=None, extra=None, nc_unmapped=True,
            pad=0.0, note=None):
        s = self.s
        probe = Inst(s, libid, ref, value, 0, 0, rot, mirror=mirror, unit=unit, desc=desc)
        top, bot = extents(probe.lib, probe.pinset)
        height = top - bot + 6.0
        self._fit(height + self.gap)
        oy = g(self.y + top + 3.0)
        ox = g(self.x)
        i = s.add(libid, ref, value, ox, oy, rot, mirror=mirror, unit=unit, desc=desc, extra=extra,
                  ref_at=(ox, oy - top - 4.8), val_at=(ox, oy - bot + 4.8))
        for num in sorted(i.pinset):
            net = pins.get(num, pins.get(i.lib["pins"][num]["name"]))
            pt = i.pin(num)
            d = side(i, num)
            if net is None:
                if nc_unmapped:
                    s.nc(*pt)
                continue
            netpin(s, pt, net, d)
        if note:
            s.text(note, ox + 14, oy - top + 1.0, 1.0)
        self.y = round(self.y + height + self.gap, 2)
        return i

    def vpass(self, libid, ref, value, top_net, bot_net, pin_top="1", pin_bot="2", note=None):
        """Vertical two-pin part, nets on both ends."""
        s = self.s
        self._fit(18 + self.gap)
        x, ytop = g(self.x), g(self.y + 5.08)
        for rot in (0, 90, 180, 270):
            probe = Inst(s, libid, ref, value, 0, 0, rot)
            ax, ay = probe.pin(pin_top)
            ox, oy = round(x - ax, 2), round(ytop - ay, 2)
            c = Inst(s, libid, ref, value, ox, oy, rot)
            b = c.pin(pin_bot)
            if abs(b[0] - x) < 0.01 and b[1] > ytop:
                i = s.add(libid, ref, value, ox, oy, rot)
                break
        else:
            raise RuntimeError(ref)
        netpin(s, i.pin(pin_top), top_net, "up")
        netpin(s, i.pin(pin_bot), bot_net, "down")
        if note:
            s.text(note, x + 6, ytop, 1.0)
        self.y = round(self.y + 18 + self.gap, 2)
        return i

    def hpass(self, libid, ref, value, left_net, right_net, pin_l="1", pin_r="2", note=None):
        """Horizontal two-pin part, nets left and right."""
        s = self.s
        self._fit(8 + self.gap)
        x, y = g(self.x + 7.62), g(self.y + 4.0)
        for rot in (0, 90, 180, 270):
            probe = Inst(s, libid, ref, value, 0, 0, rot)
            ax, ay = probe.pin(pin_l)
            ox, oy = round(x - ax, 2), round(y - ay, 2)
            c = Inst(s, libid, ref, value, ox, oy, rot)
            b = c.pin(pin_r)
            if abs(b[1] - y) < 0.01 and b[0] > x:
                i = s.add(libid, ref, value, ox, oy, rot)
                break
        else:
            raise RuntimeError(ref)
        netpin(s, i.pin(pin_l), left_net, "left")
        netpin(s, i.pin(pin_r), right_net, "right")
        if note:
            s.text(note, x - 6, y + 6.5, 1.0)
        self.y = round(self.y + 8 + self.gap, 2)
        return i

    def text(self, txt, size=1.0, h=10.0):
        self._fit(h)
        self.s.text(txt, self.x - 14, self.y, size)
        self.y = round(self.y + h, 2)

    def head(self, txt, sub=None):
        self._fit(14)
        self.s.text(txt, self.x - 14, self.y, 2.0, True)
        if sub:
            self.s.text(sub, self.x - 14, self.y + 4.5, 1.0)
        self.y = round(self.y + (11 if sub else 7), 2)
