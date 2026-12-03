# Simulation of the platform hardware

Runs with the ngspice library that ships with KiCad (`ngspice.py` drives it over ctypes, no install). Results go to `results/`.

| Script | What | Status (2026-12-02) |
|---|---|---|
| `power_sim.py` | Board A power chain: normal run, buck input ripple, reverse battery, surges / load dump (old SMBJ30CA vs proposed SM8S30A), battery divider, D-138 key-off switch, KL15 sense | done, `results/power-results.md` |
| `can_sim.py` | platform CAN bus at 500 kbit/s, terminations 2x / 1x / 0x / 3x 120 ohm, SN65HVD230 (3.3 V) and TJA1050 (5 V Pi module) driver models, sanity checks that report ERROR instead of numbers | done, `results/can-results.md` |
| `static_checks.py` | netlist checks: I2C addresses, SPI chip selects, PIN-MAP vs pin plans, 3.3 V / 5 V / 12 V rail budgets (estimates), procurement sensors vs schematic parts | done, `results/static-checks.md` (needs kicad-cli and `vehicle-defs/docs`) |
| (not written yet) | mechanical / 3D checks: box overlaps, wheel travel clearance on the bike mesh | TODO |
| (not written yet) | system / software SIL (multi-node CAN, key-off sequence): needs the multi-node SIL of `vehicle-defs/docs/ideas/multi-node-sil.md` | TODO |

Findings so far (generic models, estimates): the divider and KL15 sense give 2.6 V at 14.4 V; reverse battery is blocked by D1; an unsuppressed 400 ms load
dump (87 V, 4 ohm) puts ~180 J into the clamp: the old SMBJ30CA also let the buck input reach 51 V, the proposed SM8S30A holds it at ~37 V but the energy stays
marginal for the worst case (see `results/power-results.md`); the D-138 switch works up to an N-MOSFET Vgs(th) of 2.5 V and fails to hold at 3.0 V. The CAN bus is
clean with 2 x 120 ohm for both driver types; a third 120 ohm degrades the amplitude to about 1.5 V (3.3 V drivers) but does not fail. `static_checks.py` reports the
open items (pull-ups, rail budgets, pins on the plan's free list, missing sensors).
