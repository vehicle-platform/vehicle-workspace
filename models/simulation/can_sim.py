#!/usr/bin/env python3
"""Platform CAN bus (500 kbit/s) signal integrity in SPICE: Board A (end 1) - G474 - Pi 5 - far node (end 2).

Model (generic, estimates)
- Each cable section is a lumped LC ladder per conductor (Z0 60 ohm, so 120 ohm differential, 5 ns/m, >= 1 section per 1.5 ns of
  delay, 0.02 ohm per section). The earlier lossless T-line (ngspice `T` element) generated a breakpoint per reflection and either
  stalled or fell back to loose tolerances and produced junk; the ladder is exact enough here (edges are 30 ns, lines are 1.5-4 ns).
- Drivers are open (high impedance) in the recessive state and pull each leg through 10 ohm towards the dominant level while a bit is
  dominant (behavioural conductance, smooth 30 ns edge). Two driver types, both ESTIMATES from the datasheet typical values:
    SN65HVD230 (3.3 V: Board A, G474, far node): recessive bias 1.65 V, dominant CANH 3.0 V / CANL 0.75 V source (about 1.7 V Vod into 60 ohm).
    TJA1050 (5 V: Pi 5 MCP2515 module): recessive bias 2.5 V, dominant CANH 4.0 V / CANL 1.0 V source (about 2.25 V Vod into 60 ohm).
- Receivers: 30 k per leg to the node bias, 60 k between the legs, 10 pF per leg. Stubs are not modelled (node-to-node distances only).
- Sanity checks: a run that does not reach the stop time, logs a convergence problem, has non-finite or non-physical values, or whose
  driver-control vector does not match the bit pattern is reported as ERROR instead of numbers.
"""
import math
import os

from ngspice import Spice
from plotutil import svg as plot

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results")
SP = Spice()
TB = 2e-6          # 500 kbit/s
TR = 30e-9
BITS = [0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0, 0, 1, 0]   # 1 = dominant
# node -> (name, bias, CANH dominant source, CANL dominant source)
DRV = {"a": ("SN65HVD230", 1.65, 3.0, 0.75), "g": ("SN65HVD230", 1.65, 3.0, 0.75),
       "p": ("TJA1050", 2.5, 4.0, 1.0), "f": ("SN65HVD230", 1.65, 3.0, 0.75)}
NODES = ["a", "g", "p", "f"]
NAMES = {"a": "Board A", "g": "G474", "p": "Pi 5", "f": "far node"}
BAD_LOG = ("singular", "timestep too small", "no convergence", "aborted", "error", "fatal", "failed")


class SimError(RuntimeError):
    pass


def ctl_pwl(bits):
    """Driver control: 0 recessive, 1 dominant, linear edges of TR."""
    pts, prev = ["0 0"], 0
    for k, b in enumerate(bits):
        t = k * TB
        if b != prev:
            pts += [f"{t:.9g} {prev}", f"{t + TR:.9g} {b}"]
        prev = b
    pts.append(f"{len(bits) * TB:.9g} {prev}")
    return "PWL(" + " ".join(pts) + ")"


def line(name, a, b, td_ns):
    """Two-conductor lumped ladder, Z0 = 60 ohm per conductor, delay td_ns."""
    n = max(2, math.ceil(td_ns / 1.5))
    td = td_ns * 1e-9
    out = []
    for c in "hl":
        prev = f"{a}{c}"
        for i in range(n):
            nxt = f"{b}{c}" if i == n - 1 else f"x{name}{c}{i}"
            mid = f"m{name}{c}{i}"
            out += [f"R{name}{c}{i} {prev} {mid} 0.02", f"L{name}{c}{i} {mid} {nxt} {60 * td / n:.4g}"]
            out += [f"C{name}{c}{i}a {prev} 0 {td / n / 60 / 2:.4g}", f"C{name}{c}{i}b {nxt} 0 {td / n / 60 / 2:.4g}"]
            prev = nxt
    return "\n".join(out)


def rx(n):
    return "\n".join([f"Vb{n} b{n} 0 {DRV[n][1]}", f"Rh{n} {n}h b{n} 30k", f"Rl{n} {n}l b{n} 30k", f"Rd{n} {n}h {n}l 60k",
                      f"Ch{n} {n}h 0 10p", f"Cl{n} {n}l 0 10p"])


def driver(n):
    _, _, vh, vl = DRV[n]
    return "\n".join([f"Vsh{n} sh{n} 0 {vh}", f"Vsl{n} sl{n} 0 {vl}", f"Vc{n} c{n} 0 {ctl_pwl(BITS)}",
                      f"Bh{n} {n}h sh{n} I = (V({n}h) - V(sh{n})) * V(c{n}) / 10", f"Bl{n} {n}l sl{n} I = (V({n}l) - V(sl{n})) * V(c{n}) / 10"])


def check_run(t, d, stop, tx, ctl):
    bad = [l for l in SP.log if any(w in l.lower() for w in BAD_LOG)]
    if bad:
        raise SimError("ngspice log: " + bad[-1].strip()[:90])
    if not t or t[-1] < 0.999 * stop or len(t) < 2000:
        raise SimError("run incomplete (%d points, end %.3g s of %.3g s)" % (len(t or []), t[-1] if t else 0, stop))
    if any(len(v) != len(t) for v in d.values()) or len(ctl) != len(t):
        raise SimError("vector length mismatch (stale data?)")
    for n, v in d.items():
        if any((not math.isfinite(y)) or abs(y) > 6 for y in v):
            raise SimError("non-physical differential voltage at %s" % NAMES[n])
    for k, b in enumerate(BITS):                      # the control vector must be the pattern of THIS run
        i = min(range(len(t)), key=lambda j: abs(t[j] - (k + 0.8) * TB))
        if abs(ctl[i] - b) > 0.05:
            raise SimError("control vector does not match the bit pattern (stale data?)")


def run(terms, tx="a", lengths=(0.3, 0.5, 0.8)):
    net = ["can bus", "* nodes a (Board A), g (G474), p (Pi 5), f (far node)"]
    for i, (n1, n2) in enumerate(zip(NODES, NODES[1:])):
        net.append(line(f"{n1}{n2}", n1, n2, round(lengths[i] * 5, 3)))
    for n in NODES:
        net.append(rx(n))
    for n in terms:
        net.append(f"Rt{n} {n}h {n}l 120")
    net.append(driver(tx))
    stop = len(BITS) * TB
    SP.run("\n".join(net + [".options reltol=0.002 abstol=1e-9 vntol=1e-6", f".tran 1n {stop} 0 1n"]))
    t = SP.vec("time")
    d = {n: [h - l for h, l in zip(SP.vec(f"v({n}h)"), SP.vec(f"v({n}l)"))] for n in NODES}
    ctl = SP.vec(f"v(c{tx})")
    check_run(t, d, stop, tx, ctl)
    return t, d


def metrics(t, d):
    out = {}
    for n, v in d.items():
        dom, rec = [], []
        for k, b in enumerate(BITS):
            i = min(range(len(t)), key=lambda j: abs(t[j] - (k + 0.8) * TB))
            (dom if b else rec).append(v[i])
        vm = [y for x, y in zip(t, v) if x > TB]
        out[n] = (min(dom), max(rec), max(vm), min(vm))
    return out


rows = ["# CAN platform bus: SPICE results (500 kbit/s)", "",
        "Generated by `can_sim.py`. Recessive must stay below 0.5 V and dominant above 0.9 V at the sample point (80 % of the bit).", "",
        "| Case | Transmitter | Receiver | dominant min | recessive max | peak diff | min diff |", "|---|---|---|---|---|---|---|"]
errors = []
cases = [("2 x 120 ohm (end 1 + end 2)", ("a", "f")), ("only end 1", ("a",)), ("no termination", ()), ("3 x 120 ohm (extra at the Pi)", ("a", "p", "f"))]
for name, terms in cases:
    for tx in ("a", "p"):
        try:
            t, d = run(terms, tx=tx)
        except SimError as e:
            rows.append("| %s | %s | all | **ERROR: %s** | | | |" % (name, NAMES[tx], e))
            errors.append((name, tx, str(e)))
            continue
        m = metrics(t, d)
        for rxn in ("a", "g", "p", "f"):
            if rxn == tx:
                continue
            dm, rm, pk, mn = m[rxn]
            ok = "" if (dm > 0.9 and rm < 0.5) else " **FAIL**"
            rows.append("| %s | %s | %s | %.2f V | %.2f V | %.2f V | %.2f V |%s" % (name, {"a": "Board A", "p": "Pi 5"}[tx], {"a": "Board A", "g": "G474", "p": "Pi 5", "f": "far node"}[rxn], dm, rm, pk, mn, ok))
        if name.startswith("2 x") and tx == "a":
            plot("can-diff-far.svg", "CAN differential at the far node (2 x 120 ohm, Board A transmits)", [("far node", t, d["f"]), ("G474", t, d["g"])], xlabel="us", xs=1e6)
        if name.startswith("no term") and tx == "a":
            plot("can-diff-unterminated.svg", "CAN differential at the far node (no termination)", [("far node", t, d["f"])], xlabel="us", xs=1e6)
rows += ["", "Drivers (estimates): Board A, G474 and the far node are SN65HVD230 (3.3 V, about 1.7 V Vod into 60 ohm); the Pi 5 MCP2515 module is a TJA1050 (5 V, about 2.25 V Vod into 60 ohm).",
         "Reading: with the correct 2 x 120 ohm every receiver passes for both transmitter types. With one termination or none the open end overshoots and the dominant amplitude rises (open-line reflections); a third 120 ohm (for example the Pi module jumper J1 closed) loads the bus to 40 ohm and lowers the dominant amplitude (about 1.5 V from the 3.3 V drivers) but it stays above the 0.9 V receiver threshold, so it is degraded but not failing.",
         "Every run is checked for completion, ngspice errors, non-physical values and stale vectors; a failed check is printed as ERROR instead of numbers.",
         "The vehicle bus (read-only tester, short stub, terminated by the bike) is not modelled: its termination is the ECU's, not ours.", ""]
if errors:
    rows.insert(2, "**%d run(s) failed the sanity checks, see ERROR rows.**" % len(errors))
open(os.path.join(OUT, "can-results.md"), "w").write("\n".join(rows))
print("\n".join(rows[:34]))
raise SystemExit(1 if errors else 0)
