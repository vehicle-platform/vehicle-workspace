"""Module database for moto-platform KiCad libraries.

All coordinates in mm, origin = board lower-left, board seen from TOP (component side).
Header spec:
  name, x, y        : position of pin 1
  dir               : 'h' (pins advance +x) or 'v' (pins advance +y)
  pins              : list of pin names in pad order 1..N
  rows              : 1 or 2. For 2 rows, odd pins on row A, even on row B (morpho style)
  row_off           : (dx, dy) offset of row B from row A
  pitch             : default 2.54
  drill, dia        : pad drill / copper diameter
conf: 'H' high (well-known standard), 'M' medium (common variant), 'L' low (approx., verify)
"""

P = 2.54


def hdr(name, x, y, pins, dir="h", rows=1, row_off=(0, -P), pitch=P, drill=1.0, dia=1.7, shape="round"):
    return dict(name=name, x=x, y=y, pins=pins, dir=dir, rows=rows, row_off=row_off,
                pitch=pitch, drill=drill, dia=dia, shape=shape)


def lug(name, x, y, pins, dir="h", pitch=5.0):
    """Screw-terminal / power pads (bigger drill)."""
    return hdr(name, x, y, pins, dir=dir, pitch=pitch, drill=1.3, dia=2.6)


# ------------------------------------------------------------------ pin tables
ESP32S3_J1 = ["3V3", "3V3", "RST", "IO4", "IO5", "IO6", "IO7", "IO15", "IO16", "IO17", "IO18",
              "IO8", "IO3", "IO46", "IO9", "IO10", "IO11", "IO12", "IO13", "IO14", "5V", "GND"]
ESP32S3_J3 = ["GND", "TX/IO43", "RX/IO44", "IO1", "IO2", "IO42", "IO41", "IO40", "IO39", "IO38",
              "IO37", "IO36", "IO35", "IO0", "IO45", "IO48", "IO47", "IO21", "IO20", "IO19", "GND", "GND"]

# NUCLEO-64 (UM1724) ST morpho, F446RE
F446_CN7 = ["PC10", "PC11", "PC12", "PD2", "VDD", "E5V", "BOOT0", "GND", "NC", "NC", "NC", "IOREF",
            "PA13", "RESET", "PA14", "+3V3", "PA15", "+5V", "GND", "GND", "PB7", "GND", "PC13", "VIN",
            "PC14", "NC", "PC15", "PA0", "PH0", "PA1", "PH1", "PA4", "VBAT", "PB0", "PC2", "PC1",
            "PC3", "PC0"]
F446_CN10 = ["PC9", "PC8", "PB8", "PC6", "PB9", "PC5", "AVDD", "U5V", "GND", "NC", "PA5", "PA12",
             "PA6", "PA11", "PA7", "PB12", "PB6", "NC", "PC7", "GND", "PA9", "PB2", "PA8", "PB1",
             "PB10", "PB15", "PB4", "PB14", "PB5", "PB13", "PB3", "AGND", "PA10", "PC4", "PA2", "NC",
             "PA3", "NC"]

# NUCLEO-G474RE (Nucleo-64, MB1367): ST morpho CN7 / CN10 from UM2505 Rev 7, Table 16 (pin number order 1..38).
# Composite names are solder-bridge alternatives (e.g. "PC1/PB9").
G474_CN7 = ["PC10", "PC11", "PC12", "PD2", "VDD", "E5V", "BOOT0", "GND", "NC", "NC", "NC", "IOREF",
            "PA13", "NRST", "PA14", "3V3", "PA15", "5V", "GND", "GND", "PB7", "GND", "PC13", "VIN",
            "PC14", "NC", "PC15", "PA0", "PF0", "PA1", "PF1", "PA4", "VBAT", "PB0", "PC2", "PC1/PB9",
            "PC3", "PC0/PA15"]
G474_CN10 = ["PC9", "PC8", "PB8", "PC6", "PB9", "PC5", "VREFP", "5V_USB_CHGR", "GND", "NC", "PA5", "PA12",
             "PA6", "PA11", "PA7", "PB12", "PB6", "PB11", "PC7", "GND", "PA9", "PB2", "PA8", "PB1",
             "PB10", "PB15", "PB4", "PB14", "PB5", "PB13", "PB3", "AGND", "PA10", "PC4", "PA2/PC4", "NC",
             "PA3/PC5", "NC"]

BLUEPILL_L = ["B12", "B13", "B14", "B15", "A8", "A9", "A10", "A11", "A12", "A15", "B3", "B4", "B5",
              "B6", "B7", "B8", "B9", "5V", "GND", "3V3"]
BLUEPILL_R = ["VBAT", "C13", "C14", "C15", "A0", "A1", "A2", "A3", "A4", "A5", "A6", "A7", "B0",
              "B1", "B10", "B11", "RST", "3V3", "GND", "GND"]

NANO_L = ["D1/TX", "D0/RX", "RST", "GND", "D2", "D3", "D4", "D5", "D6", "D7", "D8", "D9", "D10",
          "D11", "D12"]
NANO_R = ["VIN", "GND", "RST", "5V", "A7", "A6", "A5", "A4", "A3", "A2", "A1", "A0", "AREF", "3V3",
          "D13"]

PI_GPIO = ["3V3", "5V", "GPIO2/SDA1", "5V", "GPIO3/SCL1", "GND", "GPIO4", "GPIO14/TXD", "GND",
           "GPIO15/RXD", "GPIO17", "GPIO18", "GPIO27", "GND", "GPIO22", "GPIO23", "3V3", "GPIO24",
           "GPIO10/MOSI", "GND", "GPIO9/MISO", "GPIO25", "GPIO11/SCLK", "GPIO8/CE0", "GND",
           "GPIO7/CE1", "GPIO0/ID_SD", "GPIO1/ID_SC", "GPIO5", "GND", "GPIO6", "GPIO12", "GPIO13",
           "GND", "GPIO19", "GPIO16", "GPIO26", "GPIO20", "GND", "GPIO21"]

OBD2 = ["1_OEM", "2_J1850+", "3_OEM", "4_CGND", "5_SGND", "6_CAN_H", "7_K_LINE", "8_OEM", "9_OEM",
        "10_J1850-", "11_OEM", "12_OEM", "13_OEM", "14_CAN_L", "15_L_LINE", "16_BAT+"]

PI_CSI15 = ["GND", "D0_N", "D0_P", "GND", "D1_N", "D1_P", "GND", "CLK_N", "CLK_P", "GND",
            "IO0", "IO1", "SCL", "SDA", "3V3"]


# STM32H7 Nucleo-144 (MB1137) ST morpho CN11/CN12, UM1974 Rev 11, Table 21 (pin number order 1..70).
H743_CN11 = ['PC10', 'PC11', 'PC12', 'PD2', 'VDD', 'E5V', 'BOOT0', 'GND', 'PF6', 'NC', 'PF7', 'IOREF', 'PA13', 'RESET', 'PA14', '3V3', 'PA15', '5V', 'GND', 'GND', 'PB7', 'GND', 'PC13', 'VIN', 'PC14', 'NC', 'PC15', 'PA0', 'PH0', 'PA1', 'PH1', 'PA4', 'VBAT', 'PB0', 'PC2', 'PC1', 'PC3', 'PC0', 'PD4', 'PD3', 'PD5', 'PG2', 'PD6', 'PG3', 'PD7', 'PE2', 'PE3', 'PE4', 'GND', 'PE5', 'PF1', 'PF2', 'PF0', 'PF8', 'PD1', 'PF9', 'PD0', 'PG1', 'PG0', 'GND', 'PE1', 'PE6', 'PG9', 'PG15', 'PG12', 'PG10', 'NC', 'PG13', 'PD9', 'PG11']
H743_CN12 = ['PC9', 'PC8', 'PB8', 'PC6', 'PB9', 'PC5', 'AVDD', 'U5V', 'GND', 'PD8', 'PA5', 'PA12', 'PA6', 'PA11', 'PA7', 'PB12', 'PB6', 'PB11', 'PC7', 'GND', 'PA9', 'PB2', 'PA8', 'PB1', 'PB10', 'PB15', 'PB4', 'PB14', 'PB5', 'PB13', 'PB3', 'AGND', 'PA10', 'PC4', 'PA2', 'PF5', 'PA3', 'PF4', 'GND', 'PE8', 'PD13', 'PF10', 'PD12', 'PE7', 'PD11', 'PD14', 'PE10', 'PD15', 'PE12', 'PF14', 'PE14', 'PE9', 'PE15', 'GND', 'PE13', 'PE11', 'PF13', 'PF3', 'PF12', 'PF15', 'PG14', 'PF11', 'GND', 'PE0', 'PD10', 'PG8', 'PG7', 'PG5', 'PG4', 'PG6']


def nucleo144_pins(prefix, n):
    names = {"CN11": H743_CN11, "CN12": H743_CN12}.get(prefix)
    return names if names else [f"{prefix}-{i}" for i in range(1, n + 1)]


# ------------------------------------------------------------------ modules
# lib: core | anomaly | safety | hud | edge-hil
M = []


def mod(**kw):
    kw.setdefault("holes", [])
    kw.setdefault("gates", "auto")
    kw.setdefault("notes", "")
    kw.setdefault("outline", "rect")
    M.append(kw)


# ============================ CORE (Part 1)
mod(lib="core", name="NUCLEO-H743ZI", prefix="U", w=70.0, h=133.34, conf="L",
    desc="STM32H743ZI Nucleo-144 (single Cortex-M7, rt-core, D-118). ST morpho CN11/CN12 + ZIO CN7..CN10.",
    step="NUCLEO-H743ZI STEP (st.com > CAD resources) / GrabCAD 'Nucleo-144'",
    notes="CN11/CN12 pin names from UM1974 Rev 11 Table 21 (ST morpho); Table 20 for the Zio names. TODO: ZIO CN7..CN10 names (Table 20) are still connector-pin numbers. Header X/Y positions are approximate: verify against the ST mechanical drawing (MB1137). The board footprint was carried over from the earlier H755 module (same Nucleo-144 size, 70 x 133.34 mm).",
    hdrs=[hdr("CN11", 3.81, 30.0, nucleo144_pins("CN11", 70), dir="v", rows=2, row_off=(P, 0)),
          hdr("CN12", 63.65, 30.0, nucleo144_pins("CN12", 70), dir="v", rows=2, row_off=(P, 0)),
          hdr("CN7", 17.0, 92.0, nucleo144_pins("CN7", 20), dir="v", rows=2, row_off=(P, 0)),
          hdr("CN10", 17.0, 40.0, nucleo144_pins("CN10", 34), dir="v", rows=2, row_off=(P, 0)),
          hdr("CN8", 48.5, 98.0, nucleo144_pins("CN8", 16), dir="v", rows=2, row_off=(P, 0)),
          hdr("CN9", 48.5, 50.0, nucleo144_pins("CN9", 30), dir="v", rows=2, row_off=(P, 0))],
    holes=[(3.5, 3.5, 3.2), (66.5, 3.5, 3.2), (3.5, 129.8, 3.2), (66.5, 129.8, 3.2)])

mod(lib="core", name="ESP32-S3-DEVKITC-1", prefix="U", w=28.0, h=69.0, conf="H",
    desc="Espressif ESP32-S3-DevKitC-1 (N16R8). J1 left, J3 right; USB connectors at the bottom. Row spacing 22.86 mm.",
    step="Espressif ESP32-S3-DevKitC-1 STEP (GrabCAD / espressif KiCad lib)",
    notes="On clone boards the width varies between 25.5 and 28 mm; the row spacing (22.86) is fixed.",
    hdrs=[hdr("J1", 2.57, 64.0, ESP32S3_J1, dir="v", pitch=-P),
          hdr("J3", 25.43, 64.0, ESP32S3_J3, dir="v", pitch=-P)])

mod(lib="core", name="SN65HVD230-MODULE", prefix="M", w=27.0, h=11.0, conf="M",
    desc="SN65HVD230 3.3 V CAN transceiver board (VP230). May carry an on-board 120R (R2); remove it on a mid-bus node.",
    step="GrabCAD 'SN65HVD230 module'",
    hdrs=[hdr("J1", 2.0, 1.69, ["3V3", "GND", "CTX", "CRX"], dir="v"),
          hdr("J2", 25.0, 4.23, ["CANH", "CANL"], dir="v")])

mod(lib="core", name="LM2596HVS-MODULE", prefix="PS", w=43.0, h=21.0, conf="M",
    desc="LM2596HVS adjustable buck (4.5-53 V in, 3 A). 4 corner pads + 2 diagonal M3 holes.",
    step="models/hardware-integration/cad-exports/lm2596_buck_module (mevcut) / GrabCAD 'LM2596 module'",
    notes="Pad positions are taken from the 'blue LM2596' clone board. HVS boards have the same size. HW-788 has a different size/pinout: if bought, it becomes a separate part.",
    hdrs=[lug("IN", 2.0, 2.5, ["IN-", "IN+"], dir="v", pitch=16.0),
          lug("OUT", 41.0, 2.5, ["OUT-", "OUT+"], dir="v", pitch=16.0)],
    holes=[(7.0, 17.5, 3.0), (36.0, 3.5, 3.0)])

mod(lib="core", name="INA226-MODULE", prefix="M", w=20.5, h=19.4, conf="M",
    desc="INA226 (CJMCU-226) I2C current/power monitor, 0.1R shunt. Separate VBUS pin.",
    step="GrabCAD 'INA226 CJMCU'",
    hdrs=[hdr("J1", 3.9, 2.0, ["VCC", "GND", "SCL", "SDA", "ALE", "VBS"], dir="h"),
          lug("J2", 5.75, 16.5, ["IN+", "IN-"], dir="h", pitch=9.0)])

mod(lib="core", name="MICROSD-MODULE-SPI", prefix="M", w=24.0, h=42.0, conf="M",
    desc="Catalex-type microSD SPI board (3.3 V regulator + level shifter).",
    step="GrabCAD 'micro SD card module catalex'",
    hdrs=[hdr("J1", 5.65, 2.0, ["GND", "VCC", "MISO", "MOSI", "SCK", "CS"], dir="h")],
    holes=[(2.5, 2.5, 3.0), (21.5, 2.5, 3.0), (2.5, 39.5, 3.0), (21.5, 39.5, 3.0)])

mod(lib="core", name="NEO-M8N-GPS-MODULE", prefix="M", w=26.0, h=36.0, conf="L",
    desc="GY-GPSV3-M8N-type u-blox NEO-M8N board with PPS output. External antenna via u.FL.",
    step="GrabCAD 'GY-NEO-M8N'",
    notes="Pin order varies by board (VCC/GND/TX/RX/PPS). Check against the silkscreen on the board.",
    hdrs=[hdr("J1", 7.92, 2.0, ["VCC", "GND", "TX", "RX", "PPS"], dir="h")],
    holes=[(2.5, 33.5, 3.0), (23.5, 33.5, 3.0)])

mod(lib="core", name="MPU6500-MODULE", prefix="M", w=15.0, h=25.0, conf="M",
    desc="GY-6500 MPU-6500 / MPU-6590 IMU board (SPI/I2C). Board C1 (M4, SPI) / Board C2 (M7, I2C), rigid mount.",
    step="GrabCAD 'GY-6500' / 'GY-521' (ayni form)",
    hdrs=[hdr("J1", 2.0, 1.5, ["VCC", "GND", "SCL/SCLK", "SDA/SDI", "EDA", "ECL", "AD0/SDO",
                                "INT", "NCS", "FSYNC"], dir="v")],
    holes=[(11.5, 3.0, 3.0), (11.5, 22.0, 3.0)])

mod(lib="core", name="OBD2-J1962", prefix="X", w=40.0, h=18.0, conf="H",
    desc="SAE J1962 16-pin OBD2 connector (Honda DLC adapter end / HIL female socket). Standard pin numbering.",
    step="GrabCAD 'OBD2 J1962 female connector'",
    notes="The CL250 DLC (4/6-pin) pinout is CONFIRM in hardware-integration section 1; this device is the 16-pin end of the adapter.",
    hdrs=[hdr("ROW1", 5.0, 12.0, OBD2[:8], dir="h", pitch=4.0, drill=1.2, dia=2.2),
          hdr("ROW2", 5.0, 6.0, OBD2[8:], dir="h", pitch=4.0, drill=1.2, dia=2.2)],
    gates="single")

# ============================ ANOMALY (Part 2)
mod(lib="anomaly", name="INMP441-MODULE", prefix="MIC", w=14.0, h=14.0, outline="circle", conf="M",
    desc="INMP441 I2S MEMS microphone board (round, 2x3 pins).",
    step="GrabCAD 'INMP441'",
    hdrs=[hdr("J1", 4.46, 3.0, ["SCK", "WS", "L/R"], dir="h"),
          hdr("J2", 4.46, 11.0, ["SD", "VDD", "GND"], dir="h")])

mod(lib="anomaly", name="BME280-MODULE", prefix="M", w=15.0, h=12.0, conf="M",
    desc="GY-BME280 6-pin (I2C/SPI) ambient temperature/pressure/humidity.",
    step="GrabCAD 'GY-BME280'",
    hdrs=[hdr("J1", 1.15, 1.5, ["VCC", "GND", "SCL", "SDA", "CSB", "SDO"], dir="h")])

mod(lib="anomaly", name="ADXL345-GY291", prefix="M", w=20.0, h=16.0, conf="M",
    desc="GY-291 ADXL345 accelerometer (used over SPI). Engine block / swingarm.",
    step="GrabCAD 'GY-291 ADXL345'",
    hdrs=[hdr("J1", 1.11, 1.5, ["GND", "VCC", "CS", "INT1", "INT2", "SDO", "SDA/SDI", "SCL/SCLK"],
              dir="h", pitch=2.54)],
    holes=[(2.5, 13.0, 3.0), (17.5, 13.0, 3.0)])

mod(lib="anomaly", name="MAX31856-MODULE", prefix="M", w=20.0, h=25.0, conf="L",
    desc="MAX31856 thermocouple (K-type EGT) amplifier, SPI.",
    step="GrabCAD 'MAX31856 breakout'",
    notes="Generic clone pin order; the Adafruit board has extra VIN/3Vo pins.",
    hdrs=[hdr("J1", 2.0, 2.0, ["VCC", "GND", "SCK", "SDO", "SDI", "CS", "DRDY", "FLT"], dir="h",
              pitch=2.2),
          lug("TC", 6.5, 21.5, ["T+", "T-"], dir="h", pitch=7.0)])

mod(lib="anomaly", name="ACS758-200B-MODULE", prefix="M", w=38.0, h=30.0, conf="L",
    desc="ACS758LCB-200B Hall current sensor board (+/-200 A). IP+/IP- high-current terminals.",
    step="GrabCAD 'ACS758 module'",
    hdrs=[hdr("J1", 2.0, 12.46, ["VCC", "GND", "VOUT"], dir="v"),
          hdr("IP", 33.0, 7.0, ["IP+", "IP-"], dir="v", pitch=16.0, drill=4.2, dia=7.0)])

mod(lib="anomaly", name="MLX90614-GY906", prefix="M", w=11.0, h=17.0, conf="M",
    desc="GY-906 MLX90614 non-contact IR thermometer (I2C). TO-39 can on the top side.",
    step="GrabCAD 'GY-906 MLX90614'",
    hdrs=[hdr("J1", 1.69, 1.5, ["VIN", "GND", "SCL", "SDA"], dir="h")])

mod(lib="anomaly", name="LJ12A3-4-Z-BX", prefix="S", w=12.5, h=6.0, conf="H",
    desc="LJ12A3-4-Z/BX inductive NPN sensor (cabled). Footprint = 3-pin JST-XH harness inlet.",
    step="GrabCAD 'LJ12A3-4-Z/BX' (M12x60 govde)",
    notes="12 V output -> 3.3 V level shifting is on Board B.",
    hdrs=[hdr("J1", 3.75, 3.0, ["BRN_+V", "BLU_0V", "BLK_OUT"], dir="h", pitch=2.5)])

mod(lib="anomaly", name="PC817-4CH-MODULE", prefix="M", w=48.0, h=41.0, conf="L",
    desc="PC817 4-channel optocoupler isolation board (12 V -> 3.3 V read-only tap).",
    step="GrabCAD 'PC817 4 channel optocoupler module'",
    notes="Input/output terminal order varies by manufacturer; always check against the board.",
    hdrs=[lug("IN", 4.0, 5.5, ["IN1", "IN2", "IN3", "IN4", "IGND"], dir="v", pitch=7.5),
          hdr("OUT", 44.0, 12.95, ["VCC", "OUT1", "OUT2", "OUT3", "OUT4", "GND"], dir="v")],
    holes=[(3.0, 38.0, 3.0), (45.0, 38.0, 3.0)])

mod(lib="anomaly", name="VL53L1X-TOF400C", prefix="M", w=25.0, h=13.0, conf="M",
    desc="TOF400C VL53L1X 4 m ToF laser distance sensor (suspension stroke, later stage).",
    step="GrabCAD 'VL53L1X module'",
    hdrs=[hdr("J1", 6.15, 1.5, ["VIN", "GND", "SCL", "SDA", "XSHUT", "GPIO1"], dir="h")],
    holes=[(2.5, 9.5, 2.2), (22.5, 9.5, 2.2)])

mod(lib="anomaly", name="AS5600-MODULE", prefix="M", w=23.0, h=23.0, conf="M",
    desc="AS5600 12-bit magnetic angle encoder (swingarm/steering angle, later stage).",
    step="GrabCAD 'AS5600 magnetic encoder module'",
    hdrs=[hdr("J1", 3.88, 2.0, ["VCC", "OUT", "GND", "DIR", "SCL", "SDA", "GPO"], dir="h")],
    holes=[(3.0, 20.0, 3.0), (20.0, 20.0, 3.0)])

# ============================ SAFETY (Part 3)
mod(lib="safety", name="NUCLEO-G474RE", prefix="U", w=70.0, h=82.5, conf="L",
    desc="STM32G474RE Nucleo-64 (safety-node MCU on the platform CAN bus, D-118; fallback NUCLEO-G431RB). ST morpho CN7/CN10 (UM2505).",
    step="st.com NUCLEO-G474RE STEP / GrabCAD 'Nucleo-64'",
    notes="The morpho table was assumed to match the F446RE (UM1724), only PH0/PH1 -> PF0/PF1 changed. TODO: verify every pin against UM2505. The Arduino headers (CN5/6/8/9) were not added because they carry the same signals as morpho. NUCLEO-G431RB uses the same Nucleo-64 footprint. X/Y approximate (from the F446RE module).",
    hdrs=[hdr("CN7", 3.3, 63.0, G474_CN7, dir="v", rows=2, row_off=(P, 0), pitch=-P),
          hdr("CN10", 64.16, 63.0, G474_CN10, dir="v", rows=2, row_off=(P, 0), pitch=-P)])

mod(lib="safety", name="HLK-LD2451-RADAR", prefix="M", w=35.0, h=18.0, conf="L",
    desc="Hi-Link HLK-LD2451 24 GHz vehicle-detection radar (blind spot), UART.",
    step="hlktech.net LD2451 3D / GrabCAD",
    notes="Pin pitch and order must be verified from the datasheet (a 1.25 mm connector variant may exist).",
    hdrs=[hdr("J1", 13.69, 2.0, ["5V", "GND", "TX", "RX"], dir="h")])

mod(lib="safety", name="WS2812B-RING-12", prefix="LED", w=37.0, h=37.0, outline="circle", conf="M",
    desc="12-LED WS2812B NeoPixel ring (outer O37 mm). Cornering light.",
    step="GrabCAD 'NeoPixel ring 12'",
    hdrs=[hdr("J1", 14.69, 4.5, ["DIN", "5V", "GND", "DOUT"], dir="h", drill=0.9, dia=1.6)])

mod(lib="safety", name="PN532-NFC-MODULE", prefix="M", w=43.0, h=41.0, conf="M",
    desc="PN532 NFC V3 board (red). I2C/HSU 4-pin + SPI 8-pin header.",
    step="GrabCAD 'PN532 NFC module V3'",
    hdrs=[hdr("I2C", 16.69, 2.0, ["GND", "VCC", "SDA/TXD", "SCL/RXD"], dir="h"),
          hdr("SPI", 40.5, 11.61, ["SCK", "MISO", "MOSI", "SS", "VCC@SPI", "GND@SPI", "IRQ", "RSTO"],
              dir="v")],
    holes=[(3.0, 38.0, 3.0), (40.0, 38.0, 3.0)])

mod(lib="safety", name="LATCHING-RELAY-2COIL", prefix="K", w=29.0, h=12.7, conf="L",
    desc="12 V bistable (latching) 2-coil relay for the starter-relay coil immobilizer (default unlocked).",
    step="Uretici STEP (Hongfa HFE20 / Omron G6AK vb. secilen modele gore)",
    notes="Generic DIP layout; correct the pad positions per the datasheet of the chosen relay model.",
    hdrs=[hdr("A", 2.0, 2.5, ["SET+", "RESET+", "COIL-"], dir="h", pitch=5.08, drill=1.1, dia=2.0),
          hdr("B", 17.0, 2.5, ["COM", "NO", "NC"], dir="h", pitch=5.08, drill=1.3, dia=2.4)],
    gates="single")

mod(lib="safety", name="SIM800L-MODULE", prefix="M", w=25.0, h=23.0, conf="M",
    desc="SIM800L GSM/GPRS mini board (parked-mode notification). VCC 3.4-4.4 V, 2 A peak.",
    step="GrabCAD 'SIM800L module'",
    hdrs=[hdr("L", 1.5, 3.15, ["NET", "VCC", "RST", "RXD", "TXD", "GND"], dir="v"),
          hdr("R", 23.5, 3.15, ["SPK-", "SPK+", "MIC-", "MIC+", "DTR", "RING"], dir="v")])

mod(lib="safety", name="PI-CAMERA-MODULE-3", prefix="CAM", w=25.0, h=24.0, conf="H",
    desc="Raspberry Pi Camera Module 3 (15-pin 1 mm FPC). The Pi 5 side is 22-pin: an adapter cable is needed.",
    step="raspberrypi.com Camera Module 3 STEP",
    hdrs=[hdr("FPC", 5.5, 1.0, PI_CSI15, dir="h", pitch=1.0, drill=0, dia=0)],
    holes=[(2.0, 2.0, 2.2), (23.0, 2.0, 2.2), (2.0, 14.5, 2.2), (23.0, 14.5, 2.2)])

# ============================ HUD (Part 4)
mod(lib="hud", name="SSD1306-OLED-096-I2C", prefix="DSP", w=27.0, h=27.0, conf="M",
    desc="0.96 inch 128x64 SSD1306 I2C OLED (4-pin).",
    step="GrabCAD 'SSD1306 0.96 OLED'",
    hdrs=[hdr("J1", 9.69, 25.0, ["GND", "VCC", "SCL", "SDA"], dir="h")],
    holes=[(2.0, 2.0, 2.0), (25.0, 2.0, 2.0), (2.0, 25.0, 2.0), (25.0, 25.0, 2.0)])

mod(lib="hud", name="MICRO-OLED-049-I2C", prefix="DSP", w=15.0, h=13.0, conf="L",
    desc="0.42/0.49 inch micro OLED I2C (4-pin), helmet HUD source.",
    step="GrabCAD '0.49 OLED 64x32'",
    hdrs=[hdr("J1", 3.69, 1.5, ["GND", "VCC", "SCL", "SDA"], dir="h")])

mod(lib="hud", name="MAX98357A-MODULE", prefix="M", w=18.0, h=19.0, conf="M",
    desc="MAX98357A I2S 3 W class-D amplifier.",
    step="GrabCAD 'MAX98357A breakout'",
    hdrs=[hdr("J1", 1.38, 1.5, ["LRC", "BCLK", "DIN", "GAIN", "SD", "GND", "VIN"], dir="h"),
          lug("SPK", 6.0, 16.5, ["SPK+", "SPK-"], dir="h", pitch=3.5)])

mod(lib="hud", name="TP4056-TYPEC-PROT", prefix="M", w=26.0, h=17.0, conf="M",
    desc="TP4056 Type-C 1S LiPo charger + DW01 protection board.",
    step="GrabCAD 'TP4056 type-c module'",
    hdrs=[hdr("IN", 2.0, 4.0, ["IN-", "IN+"], dir="v", pitch=9.0, drill=1.0, dia=2.2),
          hdr("BAT", 13.0, 4.0, ["B-", "B+"], dir="v", pitch=9.0, drill=1.0, dia=2.2),
          hdr("OUT", 24.0, 4.0, ["OUT-", "OUT+"], dir="v", pitch=9.0, drill=1.0, dia=2.2)],
    gates="single")

mod(lib="hud", name="LIPO-1S-JSTPH2", prefix="BT", w=8.0, h=6.0, conf="H",
    desc="3.7 V 1S LiPo (with protection circuit), JST-PH 2.0 mm 2-pin connection.",
    step="Pil: 50x34x8 kutu modeli / JST-PH 2P STEP",
    hdrs=[hdr("J1", 3.0, 3.0, ["BAT+", "BAT-"], dir="h", pitch=2.0, drill=0.8, dia=1.4)])

mod(lib="hud", name="SPEAKER-8R-2P", prefix="LS", w=6.0, h=4.0, conf="H",
    desc="8 ohm 1-2 W thin speaker, 2-pin wire inlet.",
    step="GrabCAD '28mm speaker'",
    hdrs=[hdr("J1", 1.73, 2.0, ["+", "-"], dir="h")])

# ============================ EDGE + HIL (Part 5)
mod(lib="edge-hil", name="RASPBERRY-PI-5", prefix="U", w=85.0, h=56.0, conf="H",
    desc="Raspberry Pi 5, 40-pin GPIO header (HAT standard), 58x49 M2.5 hole pattern.",
    step="raspberrypi.com Pi 5 STEP (datasheets.raspberrypi.com)",
    hdrs=[hdr("GPIO", 8.37, 51.23, PI_GPIO, dir="h", rows=2, row_off=(0, P))],
    holes=[(3.5, 3.5, 2.7), (61.5, 3.5, 2.7), (3.5, 52.5, 2.7), (61.5, 52.5, 2.7)])

mod(lib="edge-hil", name="MCP2515-TJA1050-MODULE", prefix="M", w=40.0, h=28.0, conf="M",
    desc="MCP2515 + TJA1050 SPI CAN board (8 MHz crystal). TJA1050 runs at 5 V: mind the level shifting against the Pi 3.3 V SPI.",
    step="GrabCAD 'MCP2515 CAN module'",
    notes="J1 jumper = 120R termination.",
    hdrs=[hdr("J1", 2.0, 6.38, ["INT", "SCK", "SI", "SO", "CS", "GND", "VCC"], dir="v"),
          lug("CAN", 37.0, 11.5, ["CAN_H", "CAN_L"], dir="v", pitch=5.0)],
    holes=[(5.0, 2.5, 3.0), (35.0, 25.5, 3.0)])

mod(lib="edge-hil", name="HCW-P715-BUCK-5V5A", prefix="PS", w=54.0, h=29.0, conf="L",
    desc="HCW-P715 9-36 V -> 5 V 5 A buck (Pi 5 supply).",
    step="GrabCAD '5V 5A buck module'",
    hdrs=[lug("IN", 3.0, 9.0, ["IN+", "IN-"], dir="v", pitch=11.0),
          lug("OUT", 51.0, 9.0, ["OUT+", "OUT-"], dir="v", pitch=11.0)])

mod(lib="edge-hil", name="NUCLEO-F446RE", prefix="U", w=70.0, h=82.5, conf="M",
    desc="STM32F446RE Nucleo-64 (HIL simulator). ST morpho CN7/CN10 (UM1724).",
    step="st.com NUCLEO-F446RE STEP / GrabCAD 'Nucleo-64'",
    notes="The Arduino headers (CN5/6/8/9) were not added because they carry the same signals as morpho. X/Y approximate.",
    hdrs=[hdr("CN7", 3.3, 63.0, F446_CN7, dir="v", rows=2, row_off=(P, 0), pitch=-P),
          hdr("CN10", 64.16, 63.0, F446_CN10, dir="v", rows=2, row_off=(P, 0), pitch=-P)])

mod(lib="edge-hil", name="STM32F103-BLUEPILL", prefix="U", w=22.8, h=53.0, conf="H",
    desc="STM32F103C8T6 Blue Pill. Row spacing 15.24 mm, USB at the top.",
    step="GrabCAD 'STM32 Blue Pill'",
    hdrs=[hdr("L", 3.78, 50.0, BLUEPILL_L, dir="v", pitch=-P),
          hdr("R", 19.02, 50.0, BLUEPILL_R, dir="v", pitch=-P)])

mod(lib="edge-hil", name="ARDUINO-NANO", prefix="U", w=18.0, h=45.0, conf="H",
    desc="Arduino Nano (on hand), alternative HIL fault/supply node. Row spacing 15.24 mm.",
    step="arduino.cc Nano STEP",
    hdrs=[hdr("L", 1.38, 4.72, NANO_L, dir="v"),
          hdr("R", 16.62, 4.72, NANO_R, dir="v")])

mod(lib="edge-hil", name="MCP4725-DAC-MODULE", prefix="M", w=18.0, h=21.0, conf="M",
    desc="MCP4725 12-bit I2C DAC (programmable supply reference).",
    step="GrabCAD 'MCP4725 module'",
    hdrs=[hdr("J1", 2.65, 1.5, ["VCC", "GND", "SCL", "SDA", "A0", "OUT"], dir="h")])
