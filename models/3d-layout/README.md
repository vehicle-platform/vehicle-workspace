# 3D models of the platform hardware

All files are generated: `python3 ../kicad-projects/_generator/gen_pcb.py` (boards) and `gen_assembly.py` (enclosures + system), `gen_3d.py` (box layouts). Open `.kicad_pcb` files in KiCad (View > 3D Viewer); `.glb` and `.step` are exports; `previews/*.png` are renders.

| Folder / file | What | Source of the 3D parts |
|---|---|---|
| `board-a/` (7x7 cm) | Board A perfboard: buck, INA226, 2x SN65, microSD, terminal, D1, TVS, L1, C1, divider | KiCad models + own VRML modules |
| `board-b/` (7x9 cm) | Board B: PC817 4-ch, MAX31856, terminals, 74HC14, caps, resistors | same |
| `c1-io/` (4x6 cm) | C1-IO: 74AHCT125, 74HC123, optos, MOSFETs, terminals | same |
| `pi-mezzanine/` (6x8 cm) | Pi 5 mezzanine: HCW-P715, INA226 #2, MCP2515 | same |
| `nucleo-h743zi2/`, `nucleo-g474re/`, `raspberry-pi5/` | vendor boards, own approximate models at the real board size | own VRML (positions of connectors approximate: verify with ST MB1364 / UM2505 and the Raspberry Pi 5 mechanical drawing) |
| `assembly/main-box/` | 170x120x55 box: Nucleo-H743 + Board A + Board B on standoffs/columns, glands | assembly |
| `assembly/safety-box/` | G474 Nucleo + C1-IO | assembly |
| `assembly/pi-box/` | Pi 5 + mezzanine | assembly |
| `assembly/imu-box/` | small IP65 box with an MPU module on rigid standoffs (C1-IMU and C2) | assembly |
| `assembly/system/` | all boxes + cable runs (exploded floor plan, NOT bike positions: Q-034) | assembly |
| `bike/` (OBJ git-ignored), `bike-placement-table.md`, `previews/bike-placement-*.png` | placement of every box, sensor and cable on the bike (pass 1, placeholders) | `gen_bike_3d.py` |
| `*.obj`, `FIT-REPORT.txt` | simple box layouts and the fit report | `gen_3d.py` |
| `previews/*.png` | renders of every model | `kicad-cli pcb render` |

Sensors in `assembly/system/`: ADXL345 x2, MAX31856 + K probe + EGT bung, MLX90614, BME280, ACS758, LJ12A3 x2, NTC x3 + sump adapter, spark pickup, VL53L1X x2, AS5600, TPMS x2, HLK-LD2451 x2, LED rings x2, mirror LED, taps, relay, PN532, Pi camera, INMP441, DLC.

Official model: the Raspberry Pi 5 STEP (Raspberry Pi Ltd, MIT licence, 77 MB) is used when it sits in `local/refs-rpi/x/` and `USE_OFFICIAL_PI=1 ONLY_PI=1 python3 gen_assembly.py` is run (slow; not committed). ST does not publish a public STEP for the Nucleo boards (login needed), so those stay own approximate models. Deutsch DT, ferrite, pressure sensors, suspension pot, WS2812B strip, CAN HAT and AI HAT+ are approximate own models (no public STEP).

Not modelled: the Pi GPIO socket (underside), cable glands' inner parts, wires inside the boxes (Board B uses the real JST-XH 8-pin model for the Scale 1B port).
