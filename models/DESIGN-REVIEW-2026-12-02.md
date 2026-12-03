# Design review 2026-12-02 (Board A power worktree)

Scope: `models/kicad-lib`, `models/kicad-projects`, `models/simulation`. Everything below is generated from the generators; nothing was hand-edited in KiCad. All electrical numbers from simulation and from `static_checks.py` are generic-model estimates, not qualification.

## 1. Findings from the review

### Simulation
- **CAN simulation was untrustworthy.** The old `can_sim.py` used ngspice lossless `T` lines with 1.5-4 ns delays. Every reflection becomes a breakpoint, the run stalled or fell back to loose tolerances and the vectors produced junk (recessive 2.25 V at the correct 2 x 120 ohm, 0.00 V dominant at 3 x 120 ohm). Cause: the transmission-line element, not the circuit.
- **Reverse-battery row of `power_sim.py` was an artefact.** It printed `+12V_PROT = -14.4 V` after D1: a floating node in the simulator. A 100 kohm leakage path of the buck input was added; the node now reads -0.3 V.
- **Load dump with the old SMBJ30CA:** the buck input reached 51 V (LM2596HV absolute maximum 60 V, C1 63 V) and the clamp absorbed ~184 J in the rectangular 400 ms case, far above a 600 W part. With the proposed SM8S30A the input stays at ~37 V; the energy (~187 J rectangular, ~122 J exponential) is still marginal against a rough 1/sqrt(t) derating of the 6.6 J 10/1000 us rating (~132 J at 400 ms, rule of thumb, not a datasheet value). F1 (2 A) opens on a sustained dump anyway. Whether the CL250 regulator can produce such a dump is UNVERIFIED (service manual).
- **D-138 key-off switch:** holds up to an N-MOSFET Vgs(th) of 2.5 V, fails at 3.0 V (HOLD path gives ~2.7 V at the driver). Requirement recorded: logic-level part with datasheet Vgs(th) maximum <= 2.5 V (no margin at the limit).

### Static checks (`simulation/results/static-checks.md`)
- I2C: no address conflict on any of the three buses (M7, G474, Pi). The two VL53L1X both default to 0x29; their XSHUT lines are on separate MCU pins (PE12, PE13), so the firmware must hold one in reset and re-address the other at boot.
- I2C M7 bus: eight modules plus two 4.7 k pull-ups. If each breakout carries a 10 k pull-up (unverified) the effective pull-up is ~987 ohm, right at the 3 mA sink limit (967 ohm). Measure the real modules.
- I2C G474 bus (PN532): no pull-up resistor in the schematic.
- MPU-6590 module (M326, C2 on the I2C bus): NCS is left open; in I2C mode nCS must be high (module pull-up unverified).
- SPI: every device has its own chip select on an MCU/host pin (M7: PD4, PD3, PD11; G474: PB12 through a 47 ohm series resistor and the G4 cable; Pi: CE0).
- Pin plans: 11 H743 signals (KL15_SENSE PF2, HOLD PF3, the two GSM UART pins PE7/PE8, GSM_RST PE14, XSHUT_1/2 PE12/PE13, ADXL INT1 PF9/PF10, INA226_ALERT PF11, C2_IMU_INT PF15) are marked PROVISIONAL in the schematic but sit on the **free list** of `h743-pin-plan.md` (the "v0.2" the PIN-MAP notes refer to is not in the docs). The plan must be updated before they are binding. 20 H743 and 19 G474 signals match by pin only (the plan does not spell the net names); no name/pin mismatch, no board-reserved pin used, no pin absent from the plans.
- Rails (estimates): the NUCLEO-H743ZI `E5V` worst case is ~566 mA against the 500 mA limit (typical ~330 mA), and its 3V3 worst case ~536 mA against ~500 mA. The 5 V buck is ~1.25 A typical and ~3.06 A worst case with both rings at full white (the rings are firmware-limited, so the worst case is pessimistic). The 12 V input is ~1.4 A typical and ~3.7 A worst case against F1 2 A (S1 note 6: F1..F4 are unsized). `+3V3_EXT` worst case ~93 mA against the lower bound of the PTC F5 (100 mA, TBD).
- Procurement vs schematic: no schematic part for the oil pressure/temperature sensor, the suspension linear potentiometers, the brake line pressure sensor, the shift-light WS2812B strip; the second MLX90614 and the second AS5600 (procurement 1-2) are not drawn; the alternative MPXV7002DP is not drawn.

### ERC
Zero errors in `moto-bike` and in each board project (`board-a-power`, `rt-core-h743`, `board-b-anomaly`, `safety-g474`, `pi5-box`, `system-overview`) and in `moto-bike-p0`. Warnings only: off-grid wire endpoints on the root sheet pins (327 in `moto-bike`, 105 in `system-overview`), isolated global labels in the standalone board projects (partner sheet not loaded), `pin_to_pin` on bidirectional module pins, unplaced gates of multi-unit parts. There is no committed baseline for `moto-bike` to compare the warning counts with.

## 2. Fixed in this run

1. **D-125 (English only).** Turkish descriptions and notes removed from `kicad-lib/_generator/modules.py` and `build.py` (including the `Kart:` / `Guven:` / `NOT:` labels, now `Board:` / `Confidence:` / `Note:`), libraries and all projects regenerated. a grep for Turkish-specific letters over `models/` returns nothing, and a search for common Turkish words (akim, sensoru, kart, guven, uzatma, kablo, konnektor, dogrula, yaklasik, icin) returns nothing.
2. **`can_sim.py` rewritten.** Lumped LC ladder lines instead of `T` elements; open-drain-style behavioural drivers; SN65HVD230 (3.3 V, ~1.7 V Vod into 60 ohm) for Board A / G474 / far node and TJA1050 (5 V, ~2.25 V Vod) for the Pi MCP2515 module; receiver biasing per node. Sanity checks (run reaches stop time, no ngspice error text, finite and bounded voltages, driver-control vector equals the bit pattern of this run) turn a bad run into an ERROR row and a non-zero exit code. Result: with 2 x 120 ohm every receiver passes for both transmitter types; with 3 x 120 ohm the amplitude drops to ~1.5 V (3.3 V drivers) / ~2.0 V (Pi) and still passes; one or no termination shows overshoot.
3. **`static_checks.py` added** (stdlib, `results/static-checks.md`): the five checks above, with findings printed as found. It exits 1 while MISSING items exist.
4. **Push-to-talk input (S2, PROPOSAL).** Normally-open switch connector J112 (to GND) -> 1 k series -> `PTT` net on ESP32-S3 IO1 (RTC GPIO, can wake from deep sleep) with a 10 k pull-up to `+3V3_ESP` and 100 nF. `hardware-integration.md` has no handlebar wire group, so it is labelled **G7 (PROPOSAL)**; added to the S0 block diagram, the S0 cable schedule, `CABLE-LIST.md` and `PIN-MAP.md` (new ESP32 section); `OPEN-PINS.md` lost IO1.
5. **Power protection (S1/S2/S5).** D2 value changed to `SM8S30A * (6.6 kW load-dump clamp)` (PROPOSAL) with note 11 keeping the SMBJ30CA reasoning (the SMBJ only covers short spikes); note 12 records the Vgs(th) <= 2.5 V requirement and Q11's value says so; PESD2CAN-class dual ESD diodes D120 (DLC side, `VCAN_H/L`) and D121 (next to J110, `PCAN_H/L`); the S5 sheet states that the MCP2515 module's 120 ohm jumper J1 must be OPEN (the Pi sits mid-bus). `power_sim.py` reports both clamps side by side with an added exponential load-dump case; `results/power-results.md` regenerated.
6. Generators re-run (`gen_all.py`, `gen_extra.py`, `verify_routes.py` -> final skip list 34 nets, `gen_pinmap.py`, `gen_lists.py`), ERC as above.

## 3. NOT done / needs the user or hardware

- Unverified parts and facts: SM8S30A and PESD2CAN footprints, availability and a bidirectional SM8S30CA alternative; the CL250 load-dump level; real pull-ups on the I2C modules; the GY-6500 nCS pull-up.
- Sensors without a schematic part: oil pressure/temperature sensor, brake line pressure sensor, suspension linear potentiometers, WS2812B shift-light strip, MPXV7002DP, the second MLX90614 and the second AS5600.
- PCA9615 differential I2C extenders on every long I2C run (the C2 cable G5 and the off-box sensor runs are drawn as plain I2C).
- External watchdog decision (no part drawn).
- Nucleo solder-bridge checks (UM1974 / UM2505) before first power-on: SB139 / SB119 / SB180 (PB7 LED, PA5 LED, PA0 button), SB116 / SB117 (SDMMC D0/D1), JP3 / JP1 (power source), PC1/PB9, PC0/PA15 on the G474 (see the MB1137 section below).
- NTC_4 / NTC_5 use PC2_C / PC3_C in the plan (analog switch pins); the schematic uses PC2 / PC3 on the morpho header: CONFIRM in CubeMX and UM1974 before relying on them.
- The H743 E5V / 3V3 budget and the ring brightness limit need a measurement (and probably a decision to feed the Nucleo from a different source or reduce its 3V3 loads).
- F1..F4 sizing (S1 note 6) against the 12 V budget above.
- Pin plan update for the 11 PROVISIONAL free-list pins (defs repo, needs a decision entry); the PTT pin (ESP32 IO1) and wire group G7 need a decision and an entry in `hardware-integration.md`.
- Mechanical simulation (box overlaps, wheel travel clearance) and system / software SIL (multi-node CAN, key-off sequence) are still TODO; the 3D layouts were not regenerated or re-fitted in this run.
- The `.kicad_sch` files were regenerated but not reviewed in KiCad; nothing was committed.

## 4. Board correction: NUCLEO-H743ZI (MB1137), 2026-12-02

The user confirmed that the rt-core board on hand is the older NUCLEO-H743ZI (MB1137, ST-LINK/V2-1, UM1974 Rev 11), not the NUCLEO-H743ZI2 (MB1364, UM2407) that all models assumed (defs decision D-147). Same MCU (STM32H743ZIT6, silicon rev Y, 400 MHz max).

- **Models:** generators switched to NUCLEO-H743ZI (symbol / footprint / 3D board / labels / power note). New morpho table from UM1974 Table 21 (`local/refs-st/h743_morpho_mb1137.json`, built next to the ZI2 json): every signal pin has the **same** connector pin number as on the ZI2; only power names differ (CN11-6 E5V, CN12-7 AVDD, CN12-8 U5V, CN11-14 RESET). Power: `+5V` -> CN11-6 (E5V), **JP3 on pins 1-2** (not JP2), JP1 OFF, 500 mA (UM1974 Table 7, um1974.txt:853-875); external 5 V first, USB cable second (um1974.txt:915-936).
- **Conflicts found against the MB1137 defaults:**
  1. **PB7 `EGT_DRDY` = LD2 (blue LED) through SB139** (um1974.txt:956, 1292). Moved to **PG0 (CN11-59, EXTI line 0, PROVISIONAL)**; alternative: keep PB7 and open SB139.
  2. PA5 `SPI_M7_SCK`: LD1 only if SB119 ON (default PB0, um1974.txt:954-955, 1288): CONFIRM SB119 OFF on the board.
  3. PA0 `NTC_1`: B1 only if SB180 ON (default PC13, um1974.txt:979-980, 1344): CONFIRM SB180 OFF.
  4. PB6 / the old LPUART1-VCP warning is void (no LPUART1 wiring on MB1137; VCP is USART3 PD8/PD9, um1974.txt:1069-1075).
  5. PA10 is not free (USB ID, SB125, um1974.txt:1123); PE1 is free (it is LD2 on the ZI2); PD10 free (the ZI2's USB power enable).
  6. ST morpho headers CN11 / CN12 are **not fitted** by default (um1974.txt:3173): they must be soldered or wired through the Zio headers.
  7. No net uses an Ethernet (PA1, PA2, PC1, PC4, PC5, PG11, PG13; PA7 JP6, PB13 JP7), USB (PA8-PA12, PG6, PG7), SWD / SWO or PD8 / PD9 pin: no conflict (um1974.txt:1121-1213, 1374-1380).
  8. PC8 / PC9 SDMMC: SB116 / SB117 default ON, reach CN12 (um1974.txt:1282-1284).
  9. HSE: ST-LINK MCO 8 MHz on PH0 by default (SB148 OFF, SB112 + SB149 ON, SB8 / SB9 OFF, um1974.txt:1007-1013); not a net of ours.
  10. EXTI: if `TAP_CLUTCH` PB10 / `TAP_BRAKE` PB11 are EXTI inputs they collide with PF10 / PF11 (CONFIRM they are polled or timer inputs).
- **CONFIRM on the board:** SB119, SB180, SB139 (state), JP3 position, AGND-GND tie (not described in UM1974), PC2 / PC3 vs PC2_C / PC3_C, PD8 / PD9 default (the text and Table 9 disagree).
- **Static checks / ERC:** `static_checks.py` rerun against `h743-pin-plan.md` v0.3 (0 FAIL; the 11 PROVISIONAL pins are now in the plan); ERC 0 errors in all eight projects. The E5V worst case of 566 mA still exceeds the 500 mA limit (unchanged finding).
