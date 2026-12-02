"""Sheets S2-S5 of the moto-bike project (label-based; MCU side from the pin-plan PROPOSALS)."""
import os

from helpers import Col, block_lib_text
from kicad_sch import Sch, uid

CORE, ANOM, SAFE = "moto-core:", "moto-anomaly:", "moto-safety:"
BL = "moto-blocks:"
EH = "moto-edge-hil:"
SN = CORE + "SN65HVD230-MODULE"
R, C, DZ, D4148 = "Device:R", "Device:C", "Device:D_Zener", "Diode:1N4148"
CON = lambda n: "Connector_Generic:Conn_01x%02d" % n

# ---------------------------------------------------------------- MCU / module blocks (names, nets)
H743 = [("PD0 FDCAN1_RX", "VCAN_RX"), ("PD1 FDCAN1_TX", "VCAN_TX"), ("PB5 FDCAN2_RX", "PCAN_RX"), ("PB6 FDCAN2_TX", "PCAN_TX"),
        ("PB8 I2C1_SCL", "I2C_M7_SCL"), ("PB9 I2C1_SDA", "I2C_M7_SDA"),
        ("PA5 SPI1_SCK", "SPI_M7_SCK"), ("PA6 SPI1_MISO", "SPI_M7_MISO"), ("PD7 SPI1_MOSI", "SPI_M7_MOSI"),
        ("PD11 CS_EGT", "CS_EGT"), ("PD4 CS_ADXL_ENG", "CS_ADXL_ENG"), ("PD3 CS_ADXL_ARM", "CS_ADXL_ARM"),
        ("PG0 EGT_DRDY", "EGT_DRDY"), ("PB4 EGT_FLT", "EGT_FLT"),
        ("PD5 USART2_TX", "UART_GPS_TX"), ("PD6 USART2_RX", "UART_GPS_RX"),
        ("PD12 TIM4_CH1 SPARK_IN", "SPARK_IN"), ("PD13 TIM4_CH2 WHEEL_F", "WHEEL_F"), ("PD14 TIM4_CH3 WHEEL_R", "WHEEL_R"),
        ("PD15 TIM4_CH4 GPS_PPS", "GPS_PPS"),
        ("PC8 SDMMC1_D0", "SD_D0"), ("PC9 SDMMC1_D1", "SD_D1"), ("PC10 SDMMC1_D2", "SD_D2"), ("PC11 SDMMC1_D3", "SD_D3"),
        ("PC12 SDMMC1_CK", "SD_CK"), ("PD2 SDMMC1_CMD", "SD_CMD"),
        ("PA3 ADC1 V_BAT_SENSE", "V_BAT_SENSE"), ("PA4 ADC1 I_BAT_SENSE", "I_BAT_SENSE"),
        ("PA0 ADC1 NTC_1", "NTC_1"), ("PB1 ADC1 NTC_2", "NTC_2"), ("PC0 ADC1 NTC_3", "NTC_3"),
        ("PC2_C ADC3 NTC_4", "NTC_4"), ("PC3_C ADC3 NTC_5", "NTC_5"),
        ("PB10 TAP_CLUTCH", "TAP_CLUTCH"), ("PB11 TAP_BRAKE", "TAP_BRAKE"), ("PB12 TAP_FAN", "TAP_FAN"),
        ("PE8 UART7_TX GSM", "UART_GSM_TX"), ("PE7 UART7_RX GSM", "UART_GSM_RX"), ("PE14 GSM_RST", "GSM_RST"),
        ("PE12 XSHUT_1", "XSHUT_1"), ("PE13 XSHUT_2", "XSHUT_2"),
        ("PF2 KL15_SENSE", "KL15_SENSE"), ("PF3 HOLD", "HOLD"), ("PF9 ADXL_ENG_INT1", "ADXL_ENG_INT1"), ("PF10 ADXL_ARM_INT1", "ADXL_ARM_INT1"),
        ("PF11 INA226_ALERT", "INA226_ALERT"), ("PF15 C2_IMU_INT", "C2_IMU_INT")]
G474 = [("PA11 FDCAN1_RX", "G_PCAN_RX"), ("PA12 FDCAN1_TX", "G_PCAN_TX"),
        ("PB13 SPI2_SCK", "SPI_SAFETY_SCK"), ("PB14 SPI2_MISO", "SPI_SAFETY_MISO"), ("PB15 SPI2_MOSI", "SPI_SAFETY_MOSI"),
        ("PB12 CS_IMU_SAFETY", "CS_IMU_SAFETY"), ("PA8 IMU_INT_SAFETY", "IMU_INT_SAFETY"),
        ("PB10 USART3_TX", "UART_RAD_L_TX"), ("PB11 USART3_RX", "UART_RAD_L_RX"),
        ("PC10 UART4_TX", "UART_RAD_R_TX"), ("PC11 UART4_RX", "UART_RAD_R_RX"),
        ("PC6 TIM3_CH1 RING_L", "LED_RING_L_DIN"), ("PC7 TIM3_CH2 RING_R", "LED_RING_R_DIN"),
        ("PB0 MIRROR_LED_L", "MIRROR_LED_L"), ("PB1 MIRROR_LED_R", "MIRROR_LED_R"),
        ("PC2 DEADMAN_KICK", "DEADMAN_KICK"), ("PC0 IND_L", "IND_L"), ("PC1 IND_R", "IND_R"),
        ("PC4 IMMO_SET", "IMMO_SET"), ("PC5 IMMO_RESET", "IMMO_RESET"),
        ("PC8 I2C3_SCL", "I2C_SAFETY_SCL"), ("PC9 I2C3_SDA", "I2C_SAFETY_SDA"),
        ("PA6 PIN_IN_1", "PIN_IN_1"), ("PA7 PIN_IN_2", "PIN_IN_2")]
BLOCKS = {
    "H743_RT_CORE": ("U", H743, 50.8),
    "G474_SAFETY": ("U", G474, 50.8),
    "MICROSD-SOCKET-SDMMC": ("J", [("VDD", "+3V3"), ("GND", "GND"), ("D0", "SD_D0"), ("D1", "SD_D1"), ("D2", "SD_D2"),
                                   ("D3", "SD_D3"), ("CLK", "SD_CK"), ("CMD", "SD_CMD")], 25.4),
}


# ---------------------------------------------------------------- S0 system blocks: (text, net[, "R"]) ; R = right side
SYS = {
    "SYS_BIKE_INPUTS": ("BIKE", [("G1 +12V_IGN (fused)", "", "R"), ("G1 GND", "", "R"), ("G2 DLC VCAN_H", "", "R"), ("G2 DLC VCAN_L", "", "R"),
                                 ("G2 DLC GND", "", "R"), ("G6f ADXL x2 SPI+CS", "", "R"), ("G6f EGT probe", "", "R"), ("G6f NTC x5", "", "R"),
                                 ("G6f ACS758 (starter cable)", "", "R"), ("G6f LJ12A3 F+R", "", "R"), ("G6f spark clip", "", "R"), ("G6 12 V taps (not before Q-031)", "", "R"), ("G7 PTT button (PROPOSAL)", "", "R")], 56.0),
    "SYS_MAIN_BOX": ("BOX1", [("G1 +12V_IGN", ""), ("G1 GND", ""), ("G2 VCAN_H", ""), ("G2 VCAN_L", ""), ("G2 GND", ""), ("G6f ADXL", ""),
                              ("G6f EGT", ""), ("G6f NTC", ""), ("G6f ACS758", ""), ("G6f WHEEL", ""), ("G6f SPARK", ""), ("G6 TAP", ""), ("G7 PTT button (PROPOSAL)", ""),
                              ("G3 PCAN_H", "", "R"), ("G3 PCAN_L", "", "R"), ("C1 +12V_C1", "", "R"), ("C1 +5V", "", "R"), ("C1 GND", "", "R"),
                              ("G5 +12V_C2", "", "R"), ("G5 I2C_M7_SDA", "", "R"), ("G5 I2C_M7_SCL", "", "R"), ("G5 GND", "", "R"),
                              ("P1 +12V_PI", "", "R"), ("P1 GND", "", "R")], 56.0),
    "SYS_SAFETY_BOX": ("BOX2", [("G3 PCAN_H", ""), ("G3 PCAN_L", ""), ("C1 +12V_C1", ""), ("C1 +5V", ""), ("C1 GND", ""),
                                ("G4 SPI_SAFETY + CS + INT", "", "R"), ("G4 +12V_C1", "", "R"), ("G4 GND", "", "R"),
                                ("radar L UART+5V", "", "R"), ("radar R UART+5V", "", "R"), ("ring L DIN+5V_RING", "", "R"), ("ring R DIN+5V_RING", "", "R"),
                                ("mirror LED L/R", "", "R"), ("IND_L tap", "", "R"), ("IND_R tap", "", "R"), ("starter relay coil circuit", "", "R")], 56.0),
    "SYS_C1_IMU_BOX": ("BOX3", [("G4 SPI_SAFETY + CS + INT", ""), ("G4 +12V_C1", ""), ("G4 GND", "")], 48.0),
    "SYS_C2_BOX": ("BOX4", [("G5 +12V_C2", ""), ("G5 I2C_M7_SDA", ""), ("G5 I2C_M7_SCL", ""), ("G5 GND", "")], 48.0),
    "SYS_PI_BOX": ("BOX5", [("P1 +12V_PI", ""), ("P1 GND", ""), ("G3 PCAN_H", ""), ("G3 PCAN_L", "")], 48.0),
    "SYS_BIKE_OUTPUTS": ("BIKE", [("radar L UART+5V", ""), ("radar R UART+5V", ""), ("ring L DIN+5V_RING", ""), ("ring R DIN+5V_RING", ""),
                                  ("mirror LED L/R", ""), ("IND_L tap (not cut)", ""), ("IND_R tap (not cut)", ""), ("starter relay coil (+ hidden bypass)", "")], 56.0),
}
for _n, (_p, _items, _w) in SYS.items():
    BLOCKS[_n] = (_p, _items, _w)


def put_block(col, name, ref, **kw):
    pref, items, w = BLOCKS[name]
    return col.put(BL + name, ref, name, {str(k + 1): n for k, (_, n) in enumerate(items)}, **kw)


def mk(lib, project, root, date, rev, name, title, comments):
    return Sch(lib, project, root, [root, uid("sheet", name)], title, rev, date, comments, paper="A2")


STANDALONE = bool(os.environ.get("ONLY"))
LIBP = {"+5": "power:+5V", "+3": "power:+3V3"}


def flags(s, owned, external):
    """PWR_FLAG on nets this sheet sources; external nets only in standalone board projects."""
    nets = list(owned) + (list(external) if STANDALONE else [])
    for k, net in enumerate(nets):
        x, y = round(12.7 + k * 24.13, 2), 30.48
        if net in ("GND", "AGND"):
            s.attach((x, y), "down", "power:GNDA" if net == "AGND" else "power:GND", net, 0)
            s.attach((x, y), "right", "power:PWR_FLAG", "", 5.08, flag=True)
        else:
            s.attach((x, y), "up", LIBP.get(net[:2], "power:+12V"), net, 0)
            s.attach((x, y), "right", "power:PWR_FLAG", "", 5.08, flag=True)


def nucleo(col, libid, ref, value, signals, power, units=(1, 2)):
    """Real NUCLEO symbol: every MCU pin of `signals` ({mcu pin: net}) goes to the connector pin that carries it (UM1974 / UM2505)."""
    sym = col.s.lib.get(libid)
    exact, alt = {}, {}
    for num, info in sym["pins"].items():
        nm = info["name"]
        if "/" in nm:                      # solder-bridge alternatives ("PC1/PB9"): used only when no direct pin exists
            for part in nm.split("/"):
                alt.setdefault(part.strip(), []).append(num)
        else:
            exact.setdefault(nm, []).append(num)
    byname = {k: exact.get(k) or alt.get(k, []) for k in set(exact) | set(alt)}
    placed = set()
    for u in units:
        pins = {}
        for num in sym["units"][u]:
            nm = sym["pins"][num]["name"]
            if nm in power:
                pins[num] = power[nm]
        for mcu, net in signals.items():
            for num in byname.get(mcu, []):
                if num in sym["units"][u]:
                    pins[num] = net
                    placed.add(mcu)
        col.put(libid, ref, value, pins, unit=u)
    missing = sorted(set(signals) - placed)
    if missing:
        raise RuntimeError("pins not on the morpho connectors: %s" % missing)


def sig(block):
    out = {}
    for text, net in block:
        mcu = text.split()[0].replace("_C", "")
        out[mcu] = net
    return out


H743_POWER = {"GND": "GND", "VDD": "+3V3", "3V3": "+3V3", "E5V": "+5V", "AGND": "AGND"}
G474_POWER = {"GND": "GND", "VDD": "+3V3_G", "3V3": "+3V3_G", "E5V": "+5V", "AGND": "GND"}


def banner(s, title, sub):
    s.text(title, 12.7, 10.16, 3.0, True)
    s.text(sub, 12.7, 17.0, 1.27)


# ================================================================== S2 rt-core H743
def s2(lib, P):
    s = mk(lib, *P, "S2 rt-core", "moto-bike S2 - rt-core H743 (Board A)", ["CAN, logging, GPS; MCU side = h743-pin-plan v0.1 PROPOSAL", "Header positions VERIFY in CubeMX (T6) / UM1974"])
    flags(s, ["+3V3", "+3V3_ESP", "+4V0_GSM"], ["+5V", "+12V_PROT", "GND", "AGND"])
    banner(s, "S2  RT-CORE H743  (Board A: dual CAN, microSD, GPS; connectivity node)",
           "MCU block = pin plan v0.1 PROPOSAL (not a decision); the NUCLEO-H743ZI symbol replaces it after T6. Nets are global labels (S3 uses SPI/I2C/ADC/TAP).")
    a = Col(s, 80, 30, 400, dx=125)
    a.head("VEHICLE BUS (read-only tester, D-021)", "G2: DLC Y-cable < 50 cm, NO termination (remove the module's 120 ohm)")
    a.put(CORE + "OBD2-J1962", "X1", "DLC Y-cable end (G2)", {"ROW1-4": "GND", "ROW1-5": "GND", "ROW1-6": "VCAN_H", "ROW2-6": "VCAN_L"},
          note="CL250 DLC (4/6-pin) adapter: CONFIRM")
    a.put("Device:D_TVS_Dual_AAC", "D20", "PESD2CAN * (ESD, DLC side)", {"1": "VCAN_H", "2": "VCAN_L", "3": "GND"}, note="PROPOSAL: PESD2CAN-class dual ESD diode at the DLC connector")
    a.put(SN, "U4", "SN65HVD230 #1 (vehicle)", {"J1-1": "+3V3", "J1-2": "GND", "J1-3": "VCAN_TX", "J1-4": "VCAN_RX", "J2-1": "VCAN_H", "J2-2": "VCAN_L"})
    a.head("PLATFORM BUS (D-009)", "120 ohm only at the physical ends; Board A is end 1")
    a.put(SN, "U5", "SN65HVD230 #2 (platform)", {"J1-1": "+3V3", "J1-2": "GND", "J1-3": "PCAN_TX", "J1-4": "PCAN_RX", "J2-1": "PCAN_H", "J2-2": "PCAN_L"})
    a.hpass(R, "R20", "120 R (end 1)", "PCAN_H", "PCAN_L")
    a.put("Device:D_TVS_Dual_AAC", "D21", "PESD2CAN * (ESD, J110)", {"1": "PCAN_H", "2": "PCAN_L", "3": "GND"}, note="PROPOSAL: PESD2CAN-class dual ESD diode next to J110")
    a.put(CON(3), "J10", "G3 platform bus (3.81 mm)", {"1": "PCAN_H", "2": "PCAN_L", "3": "GND"})
    b = Col(s, 205, 30, 400, dx=125)
    b.head("LOGGING + GPS")
    put_block(b, "MICROSD-SOCKET-SDMMC", "J11", note="D-072: SDMMC1 4-bit (the SPI module of the lib is not used); socket wiring CONFIRM")
    b.put(CORE + "NEO-M8N-GPS-MODULE", "M3", "NEO-M8N", {"J1-1": "+3V3", "J1-2": "GND", "J1-3": "UART_GPS_RX", "J1-4": "UART_GPS_TX", "J1-5": "GPS_PPS"},
          note="module TX -> MCU RX; 3.3 V logic. VCC 3V3 vs 5V per breakout: CONFIRM")
    b.head("CONNECTIVITY NODE (bike ESP32-S3, D-112)", "Own enclosure; platform bus via its own transceiver")
    b.put(CORE + "ESP32-S3-DEVKITC-1", "U6", "ESP32-S3 DevKitC-1", {"J1-4": "BIKE_TWAI_TX", "J1-5": "BIKE_TWAI_RX", "J1-21": "+5V", "J1-22": "GND", "J1-1": "+3V3_ESP", "J1-2": "+3V3_ESP", "J3-1": "GND", "J3-21": "GND", "J3-22": "GND"},
          note="IO4 = TWAI TX, IO5 = TWAI RX; 5 V source CONFIRM")
    b.put(CORE + "ESP32-S3-DEVKITC-1", "U6", "ESP32-S3 DevKitC-1", {"J3-1": "GND", "J3-21": "GND", "J3-22": "GND", "J3-4": "PTT"}, unit=2,
          note="IO1 = PTT input (RTC GPIO, can wake from deep sleep), PROPOSAL")
    b.head("HANDLEBAR PUSH-TO-TALK (D-047, D-121; PROPOSAL)", "wire group G7 PROPOSAL: not in hardware-integration 3.4")
    b.put(CON(2), "J12", "PTT switch (handlebar, NO) G7 *", {"1": "PTT_SW", "2": "GND"}, note="normally-open contact to GND, 22 AWG twisted pair")
    b.hpass(R, "R21", "1 k * series", "PTT_SW", "PTT")
    b.vpass(R, "R22", "10 k * pull-up", "+3V3_ESP", "PTT")
    b.vpass(C, "C61", "100 nF * debounce", "PTT", "GND", note="RC ~1 ms with the 10 k pull-up; firmware debounce on top")
    b.put(SN, "U7", "SN65HVD230 #4 (conn)", {"J1-1": "+3V3_ESP", "J1-2": "GND", "J1-3": "BIKE_TWAI_TX", "J1-4": "BIKE_TWAI_RX", "J2-1": "PCAN_H", "J2-2": "PCAN_L"})
    b.head("PARK MODE GSM (later, D-072 item 2)", "own +4V0_GSM buck: >= 2 A, set to ~4.0 V; 5 V would damage the module, 3.3 V browns it out")
    b.put(CORE + "LM2596HVS-MODULE", "U8", "LM2596HVS set to 4.0 V", {"IN-2": "+12V_PROT", "IN-1": "GND", "OUT-2": "+4V0_GSM", "OUT-1": "GND"},
          desc="LM2596HVS adjustable buck module (4.5-53 V in, 3 A).")
    b.vpass("Device:C_Polarized", "C60", "470 uF bulk (>= 2 A bursts)", "+4V0_GSM", "GND")
    b.put("moto-safety:SIM800L-MODULE", "M40", "SIM800L", {"L-2": "+4V0_GSM", "L-6": "GND", "L-3": "GSM_RST", "L-4": "UART_GSM_TX", "L-5": "UART_GSM_RX"},
          note="UART7 PE8/PE7 + reset PE14: PROVISIONAL pins (pin plan v0.2); UART level of RXD CONFIRM from the datasheet")
    b.text("BLE TPMS (2 tyre sensors, procurement 2A): received by the ESP32-S3 over BLE; no wiring, not drawn.", 1.0, 12.0)
    c = Col(s, 380, 30, 400)
    c.text("NUCLEO-H743ZI (MB1137), ST morpho CN11 / CN12 (UM1974 Rev 11, Table 21). Signals = h743-pin-plan v0.1 PROPOSAL.\nPower: +5V -> CN11 pin 6 (E5V), jumper JP3 on [1-2] (E5V), 500 mA max (7.4.2 Table 7, 7.4.3). VIN accepts 7-12 V only: the 14.4 V rail cannot feed it.\nPD0/PD1 are also on CN9; PG0 (EGT_DRDY, PROVISIONAL) replaces PB7, which carries LD2 on this board (SB139); PC2/PC3 are the digital pins (the plan's PC2_C/PC3_C: CONFIRM against the board); PA13/PA14/PB3 stay SWD.", 1.0, 20.0)
    nucleo(c, CORE + "NUCLEO-H743ZI", "U3", "NUCLEO-H743ZI", sig(H743), H743_POWER)
    s.text("Not drawn (TBD / later): SIM800L park mode (+4V0_GSM), WS2812B gear light, power-management pins (none assigned), HOLD (D-138).\n"
           "Net ownership: S3 = Board B sensors, S1 = I2C_M7 INA226, V_BAT_SENSE divider.", 12.7, 395.0, 1.27)
    fin(s)
    return s


# ================================================================== S3 Board B
def s3(lib, P):
    s = mk(lib, *P, "S3 Anomaly", "moto-bike S3 - Anomaly sensors (Board B, Scale 1B)", ["Detachable: unplugging Board B reverts to Scale 1A", "Board B holds no safety input"])
    flags(s, [], ["+3V3", "+3V3_EXT", "+12V_PROT", "+5V", "GND", "AGND"])
    banner(s, "S3  ANOMALY SENSORS  (Board B, Scale 1B, detachable)",
           "Off-box sensors are supplied from +3V3_EXT (S1 option (b), PTC per cable); in-box parts use +3V3. TAP_* are NOT connected before the Q-031 (c) decision. * = PROPOSAL")
    a = Col(s, 70, 30, 400, dx=125)
    a.head("SPI SENSORS")
    for k, (cs, ref) in enumerate((("CS_ADXL_ENG", "M4"), ("CS_ADXL_ARM", "M5"))):
        a.put(ANOM + "ADXL345-GY291", ref, "ADXL345 " + ("engine" if k == 0 else "swingarm"),
              {"J1-1": "GND", "J1-2": "+3V3_EXT", "J1-3": cs, "J1-4": "ADXL_ENG_INT1" if k == 0 else "ADXL_ARM_INT1", "J1-6": "SPI_M7_MISO", "J1-7": "SPI_M7_MOSI", "J1-8": "SPI_M7_SCK"},
              note="LiYCY 6 core; shield to GND at the H743 box only")
    a.put(ANOM + "MAX31856-MODULE", "M6", "MAX31856 (EGT)", {"J1-1": "+3V3", "J1-2": "GND", "J1-3": "SPI_M7_SCK", "J1-4": "SPI_M7_MISO", "J1-5": "SPI_M7_MOSI",
                                                           "J1-6": "CS_EGT", "J1-7": "EGT_DRDY", "J1-8": "EGT_FLT", "TC-1": "~TC_P", "TC-2": "~TC_N"})
    a.put(CON(2), "J12", "K-type probe", {"1": "~TC_P", "2": "~TC_N"})
    a.head("I2C SENSORS", "Pull-ups at the controller end: 2.2-4.7 k (on-board 10 k is weak for a long cable)")
    a.put(ANOM + "MLX90614-GY906", "M7", "MLX90614 (0x5A)", {"J1-1": "+3V3_EXT", "J1-2": "GND", "J1-3": "I2C_M7_SCL", "J1-4": "I2C_M7_SDA"})
    a.put(ANOM + "BME280-MODULE", "M8", "BME280 (0x76)", {"J1-1": "+3V3_EXT", "J1-2": "GND", "J1-3": "I2C_M7_SCL", "J1-4": "I2C_M7_SDA", "J1-5": "+3V3_EXT", "J1-6": "GND"},
          note="CSB high = I2C; SDO low = 0x76")
    a.vpass(R, "R30", "4.7 k *", "+3V3", "I2C_M7_SCL")
    a.vpass(R, "R31", "4.7 k *", "+3V3", "I2C_M7_SDA")
    b = Col(s, 195, 30, 400, dx=125)
    b.head("BATTERY CURRENT (starter cable)", "ACS758LCB-200B: mounting, fuse and cable plan CONFIRM")
    b.put(ANOM + "ACS758-200B-MODULE", "M9", "ACS758-200B", {"J1-1": "+5V", "J1-2": "GND", "J1-3": "~ACS_OUT", "IP-1": "~STARTER_A", "IP-2": "~STARTER_B"})
    b.put(CON(2), "J13", "series in starter cable", {"1": "~STARTER_A", "2": "~STARTER_B"})
    b.hpass(R, "R32", "10 k *", "~ACS_OUT", "I_BAT_SENSE", note="x0.667: 4.5 V -> 3.0 V")
    b.vpass(R, "R33", "20 k *", "I_BAT_SENSE", "AGND")
    b.vpass(C, "C30", "100 nF", "I_BAT_SENSE", "AGND")
    b.head("WHEEL SPEED (LJ12A3, D-?)", "If the output has an internal pull-up to +V, 12 V reaches the pin: CONFIRM unloaded")
    for ref, net, pu in (("M10", "WHEEL_F", "R34"), ("M11", "WHEEL_R", "R35")):
        b.put(ANOM + "LJ12A3-4-Z-BX", ref, "LJ12A3 " + net[-1], {"J1-1": "+12V_PROT", "J1-2": "GND", "J1-3": net})
        b.vpass(R, pu, "10 k * pull-up", "+3V3", net)
    b.head("SPARK PICKUP", "1N4148 + 3.3 V Zener + 74HC14: CONFIRM (proposal)")
    b.put(CON(2), "J14", "spark clip", {"1": "~SP_IN", "2": "GND"})
    b.hpass(D4148, "D30", "1N4148", "~SP_IN", "~SP_CL", pin_l="2", pin_r="1")
    b.vpass(DZ, "D31", "BZX55C3V3", "~SP_CL", "GND", pin_top="1", pin_bot="2")
    b.vpass(R, "R36", "100 k * (floating node)", "~SP_CL", "GND")
    b.put("74xx:74HC14", "U8", "74HC14", {"1": "~SP_CL", "2": "SPARK_IN"}, unit=1)
    b.put("74xx:74HC14", "U8", "74HC14", {"14": "+3V3", "7": "GND"}, unit=7)
    c = Col(s, 320, 30, 400, dx=125)
    c.head("12 V TAPS (PC817 x4)", "Not connected before Q-031 (c); read-only; opto return tied to bike GND")
    c.put(CON(4), "J15", "12 V taps", {"1": "~TAP1", "2": "~TAP2", "3": "~TAP3", "4": "GND"})
    c.put(ANOM + "PC817-4CH-MODULE", "M12", "PC817 4-ch", {"IN-1": "~TAP1", "IN-2": "~TAP2", "IN-3": "~TAP3", "IN-5": "GND", "OUT-1": "+3V3", "OUT-6": "GND",
                                                         "OUT-2": "TAP_CLUTCH", "OUT-3": "TAP_BRAKE", "OUT-4": "TAP_FAN"}, note="channel 4 spare")
    c.head("NTC x5", "10 k 0.1% + 100 nF, twisted Signal + AGND pair; NTC_4/5 on PC2_C/PC3_C: CONFIRM")
    for k in range(1, 6):
        c.vpass(R, "R4%d" % k, "10 k 0.1%", "+3V3", "NTC_%d" % k)
        c.vpass(C, "C4%d" % k, "100 nF", "NTC_%d" % k, "AGND")
        c.put(CON(2), "J2%d" % k, "NTC %d (to sensor)" % k, {"1": "NTC_%d" % k, "2": "AGND"})
    d = Col(s, 445, 30, 400)
    put_block(d, "H743_RT_CORE", "IF3")
    d.text("Interface of the NUCLEO-H743 on S2 (same net names).", 1.0, 8.0)
    d.head("OPTIONAL 2C (suspension, blow-by)", "later; XSHUT GPIOs not assigned in the pin plan; VL53L1X boot at 0x29: enable one at a time")
    for k in (1, 2):
        d.put(ANOM + "VL53L1X-TOF400C", "M1%d" % (2 + k), "VL53L1X #%d (swingarm / fork)" % k, {"J1-1": "+3V3_EXT", "J1-2": "GND", "J1-3": "I2C_M7_SCL", "J1-4": "I2C_M7_SDA", "J1-5": "XSHUT_%d" % k})
    d.put(ANOM + "AS5600-MODULE", "M15", "AS5600 (0x36, magnet on the sprocket)", {"J1-1": "+3V3_EXT", "J1-3": "GND", "J1-4": "GND", "J1-5": "I2C_M7_SCL", "J1-6": "I2C_M7_SDA"})
    d.put(ANOM + "BME280-MODULE", "M16", "BMP280/BME280 blow-by (0x77)", {"J1-1": "+3V3_EXT", "J1-2": "GND", "J1-3": "I2C_M7_SCL", "J1-4": "I2C_M7_SDA", "J1-5": "+3V3_EXT", "J1-6": "+3V3_EXT"},
          note="SDO = VCC -> 0x77 (BME280 stays 0x76). MPXV7002DP alternative: 5 V sensor + the same x0.667 divider as the ACS758")
    fin(s)
    return s


# ================================================================== S4 safety
def s4(lib, P):
    s = mk(lib, *P, "S4 Safety", "moto-bike S4 - G474 safety (C1-IO, C1-IMU) + C2", ["MCU side = g474-pin-plan v0.1 PROPOSAL", "Own MCU: nothing shared with rt-core except the platform CAN bus (D-118)"])
    flags(s, ["+3V3_G", "+5V_RING"], ["+5V", "+12V_C1", "+12V_C2", "GND"])
    banner(s, "S4  SAFETY  (G474: C1-IO + C1-IMU; rt-core chassis IMU: C2)",
           "C1-IO has its own fused branch (+12V_C1), C2 its own (+12V_C2). The G474's own 3V3 is +3V3_G. TBD values are left as TBD. * = PROPOSAL")
    a = Col(s, 70, 30, 400, dx=125)
    a.head("C1-IO  PLATFORM CAN", "G474 FDCAN1 on its own transceiver, never on the vehicle bus")
    a.put(SN, "U10", "SN65HVD230 #3 (G474)", {"J1-1": "+3V3_G", "J1-2": "GND", "J1-3": "G_PCAN_TX", "J1-4": "G_PCAN_RX", "J2-1": "PCAN_H", "J2-2": "PCAN_L"})
    a.head("LED RINGS (3.3 V -> 5 V)", "ring supply from +5V through the dead-man P-MOSFET (+5V_RING)")
    a.put("74xx:74AHCT125", "U11", "74AHCT125", {"1": "GND", "2": "LED_RING_L_DIN", "3": "~RL_5V"}, unit=1)
    a.put("74xx:74AHCT125", "U11", "74AHCT125", {"4": "GND", "5": "LED_RING_R_DIN", "6": "~RR_5V"}, unit=2)
    a.put("74xx:74AHCT125", "U11", "74AHCT125", {"14": "+5V", "7": "GND"}, unit=5)
    a.hpass(R, "R50", "330 R", "~RL_5V", "~RL_DIN")
    a.hpass(R, "R51", "330 R", "~RR_5V", "~RR_DIN")
    a.put(SAFE + "WS2812B-RING-12", "M20", "WS2812B ring L", {"J1-1": "~RL_DIN", "J1-2": "+5V_RING", "J1-3": "GND"})
    a.put(SAFE + "WS2812B-RING-12", "M21", "WS2812B ring R", {"J1-1": "~RR_DIN", "J1-2": "+5V_RING", "J1-3": "GND"})
    a.head("DEAD-MAN (D-072 item 5)", "74HC123 retriggered by a GPIO edge; R/C timing TBD; trigger pull-down")
    a.put("74xx:74HC123", "U12", "74HC123", {"1": "DEADMAN_KICK", "2": "+3V3_G", "3": "+3V3_G", "13": "~DM_Q", "14": "~DM_C", "15": "~DM_RC"}, unit=1,
          note="Rext/Cext TBD")
    a.put("74xx:74HC123", "U12", "74HC123", {"16": "+3V3_G", "8": "GND"}, unit=3)
    a.vpass(R, "R52", "10 k * pull-down", "DEADMAN_KICK", "GND")
    a.vpass(R, "R53", "Rext TBD", "+3V3_G", "~DM_RC")
    a.vpass(C, "C50", "Cext TBD", "~DM_RC", "~DM_C")
    a.put("Device:Q_PMOS", "Q10", "P-MOSFET ring switch (TBD)", {"S": "+5V", "D": "+5V_RING", "G": "~DM_Q"})
    b = Col(s, 195, 30, 400, dx=125)
    b.head("RADARS + MIRROR LEDS")
    b.put(SAFE + "HLK-LD2451-RADAR", "M22", "HLK-LD2451 L", {"J1-1": "+5V", "J1-2": "GND", "J1-3": "UART_RAD_L_RX", "J1-4": "UART_RAD_L_TX"}, note="supply + UART level CONFIRM")
    b.put(SAFE + "HLK-LD2451-RADAR", "M23", "HLK-LD2451 R", {"J1-1": "+5V", "J1-2": "GND", "J1-3": "UART_RAD_R_RX", "J1-4": "UART_RAD_R_TX"})
    for side_, ref, q in (("L", "J30", "Q11"), ("R", "J31", "Q12")):
        b.put("Device:Q_NMOS", q, "N-MOSFET mirror LED %s (TBD)" % side_, {"G": "MIRROR_LED_" + side_, "S": "GND", "D": "~ML_%s" % side_})
        b.put(CON(2), ref, "mirror LED %s (R TBD)" % side_, {"1": "+5V", "2": "~ML_%s" % side_})
    b.head("TURN-SIGNAL INPUTS (D-075 item 4)", "dead / broken input reads 'not signalling' (warning only)")
    for ref, rr, dd, net in (("U13", "R54", "D32", "IND_L"), ("U14", "R55", "D33", "IND_R")):
        b.put(CON(2), "J32" if net == "IND_L" else "J33", net + " tap (not cut)", {"1": "~%s_12V" % net, "2": "~%s_RET" % net})
        b.hpass(R, rr, "series R for >= 16 V TBD", "~%s_12V" % net, "~%s_A" % net)
        b.put("Isolator:PC817", ref, "PC817 " + net, {"1": "~%s_A" % net, "2": "~%s_RET" % net, "3": "GND", "4": net})
        b.hpass("Device:D", dd, "reverse diode", "~%s_RET" % net, "~%s_A" % net, pin_l="2", pin_r="1")
        b.vpass(R, rr + "P", "pull-up (CTR) TBD", "+3V3_G", net)
    c = Col(s, 320, 30, 400, dx=125)
    c.head("IMMOBILIZER (invariant 6)", "starter-relay coil only; default unlocked; hidden bypass; pulse drive; pull-downs")
    for q, net, nm in (("Q13", "IMMO_SET", "SET"), ("Q14", "IMMO_RESET", "RESET")):
        c.put("Device:Q_NMOS", q, "N-MOSFET %s driver (TBD)" % nm, {"G": net, "S": "GND", "D": "~COIL_" + nm})
        c.vpass(R, "R6" + nm[0], "10 k * gate pull-down", net, "GND")
    c.put(SAFE + "LATCHING-RELAY-2COIL", "K1", "latching relay", {"A-1": "~COIL_SET", "A-2": "~COIL_RESET", "A-3": "+12V_C1", "B-1": "~STARTER_COM", "B-2": "~STARTER_NO"},
          note="coil polarity / pin roles TBD with the relay data")
    c.vpass("Device:D", "D34", "flyback SET", "+12V_C1", "~COIL_SET")
    c.vpass("Device:D", "D35", "flyback RESET", "+12V_C1", "~COIL_RESET")
    c.put(CON(2), "J34", "starter relay coil circuit", {"1": "~STARTER_COM", "2": "~STARTER_NO"})
    c.put("Switch:SW_SPST", "SW1", "hidden bypass", {"1": "~STARTER_COM", "2": "~STARTER_NO"})
    c.head("PN532 + PIN INPUT")
    c.put(SAFE + "PN532-NFC-MODULE", "M24", "PN532 (I2C 0x24)", {"I2C-1": "GND", "I2C-2": "+3V3_G", "I2C-3": "I2C_SAFETY_SDA", "I2C-4": "I2C_SAFETY_SCL"}, note="interface TBD")
    c.put(CON(2), "J35", "PIN input (hardware TBD)", {"1": "PIN_IN_1", "2": "PIN_IN_2"})
    d = Col(s, 445, 30, 400, dx=125)
    d.head("C1-IMU (own box, cable G4)", "LDO fed from the C1-IO branch; 33-100 ohm on every SPI line")
    d.put(CON(8), "J36", "G4 cable, 8 core LiYCY (C1-IO side)", {"1": "SPI_SAFETY_SCK", "2": "SPI_SAFETY_MOSI", "3": "SPI_SAFETY_MISO", "4": "CS_IMU_SAFETY",
                                                              "5": "IMU_INT_SAFETY", "6": "+12V_C1", "7": "GND"})
    for k, (a_, b_) in enumerate((("SPI_SAFETY_SCK", "~I_SCK"), ("SPI_SAFETY_MOSI", "~I_MOSI"), ("SPI_SAFETY_MISO", "~I_MISO"), ("CS_IMU_SAFETY", "~I_CS"))):
        d.hpass(R, "R7%d" % k, "47 R *", a_, b_)
    d.put("Regulator_Linear:AMS1117-3.3", "U15", "LDO C1-IMU (TBD)", {"3": "+12V_C1", "1": "GND", "2": "+3V3_C1"}, note="12 V in: dropout/dissipation CONFIRM")
    d.put(CORE + "MPU6500-MODULE", "M25", "MPU-6500 (G474 IMU, SPI)",
          {"J1-1": "+3V3_C1", "J1-2": "GND", "J1-3": "~I_SCK", "J1-4": "~I_MOSI", "J1-7": "~I_MISO", "J1-8": "IMU_INT_SAFETY", "J1-9": "~I_CS"},
          note="SPI mode; pin use per module variant CONFIRM")
    d.head("C2 (rt-core chassis IMU, own box, cable G5)", "I2C 0x68; +3V3_C2 from its own branch")
    d.put(CON(6), "J37", "G5 cable (Board A side), 6 core", {"1": "I2C_M7_SDA", "2": "GND", "3": "+12V_C2", "4": "I2C_M7_SCL", "5": "C2_IMU_INT"}, note="6th core spare; with 4 cores INT is polled (CONFIRM)")
    d.put("Regulator_Linear:AMS1117-3.3", "U16", "LDO C2 (TBD)", {"3": "+12V_C2", "1": "GND", "2": "+3V3_C2"})
    d.put(CORE + "MPU6500-MODULE", "M26", "MPU-6590 marked board (C2)",
          {"J1-1": "+3V3_C2", "J1-2": "GND", "J1-3": "I2C_M7_SCL", "J1-4": "I2C_M7_SDA", "J1-7": "GND", "J1-8": "C2_IMU_INT"}, note="chip CONFIRM (WHO_AM_I)")
    e = Col(s, 570, 30, 400)
    e.text("NUCLEO-G474RE (MB1367), ST morpho CN7 / CN10 (UM2505 Rev 7, Table 16). Signals = g474-pin-plan v0.1 PROPOSAL.\nPower: +5V -> CN7 pin 6 (E5V), JP5 on [5-6] E5V, 500 mA max; VIN is 7-12 V only. AGND is tied to GND on the board (SB11 ON).\nPC1/PB9, PC0/PA15, PA2/PC4, PA3/PC5 share a pin by solder bridge: check the SBs before use. PB8 = BOOT0 (CN10-3): never assign.", 1.0, 20.0)
    nucleo(e, "moto-safety:NUCLEO-G474RE", "U9", "NUCLEO-G474RE", sig(G474), G474_POWER)
    s.text("G474 3V3 comes from its own Nucleo (+3V3_G): never merged with the H743 +3V3. G474 never touches the vehicle bus.", 12.7, 395.0, 1.27)
    fin(s)
    return s


# ================================================================== S5 Raspberry Pi 5
def s5(lib, P):
    s = mk(lib, *P, "S5 Pi 5", "moto-bike S5 - Raspberry Pi 5 box", ["Own box: HCW-P715 5 V 5 A buck + INA226 #2 + MCP2515 (D-044)", "The Pi is never fed from the LM2596"])
    flags(s, ["+3V3_PI", "+5V_PI", "+5V_PI_BUCK"], ["+12V_PI", "GND"])
    banner(s, "S5  RASPBERRY PI 5  (own box, 2nd-story power/CAN board)",
           "P1 delivers fused +12V_PI. The Pi's own 3V3 is +3V3_PI (not the Nucleo's). MCP2515 outputs are 5 V: divided to 3.3 V (option (a)). * = PROPOSAL")
    a = Col(s, 80, 30, 400, dx=125)
    a.head("POWER")
    a.put(CON(2), "J40", "P1 from Board A", {"1": "+12V_PI", "2": "GND"})
    a.put(EH + "HCW-P715-BUCK-5V5A", "PS2", "HCW-P715 9-36 V > 5 V 5 A", {"IN-1": "+12V_PI", "IN-2": "GND", "OUT-1": "+5V_PI_BUCK", "OUT-2": "GND"},
          note="Pi 5 needs 5 V 5 A; the LM2596 cannot feed it")
    a.put(CORE + "INA226-MODULE", "M30", "INA226 #2 (0x40, Pi I2C)",
          {"J1-1": "+3V3_PI", "J1-2": "GND", "J1-3": "PI_I2C_SCL", "J1-4": "PI_I2C_SDA", "J2-1": "+5V_PI_BUCK", "J2-2": "+5V_PI", "J1-6": "+5V_PI"},
          desc="INA226 I2C current/power monitor module (CJMCU-226, 0.1 ohm shunt).")
    b = Col(s, 205, 30, 400, dx=125)
    b.head("CAN (MCP2515)", "module jumper J1 (120 ohm) must be OPEN: the Pi sits mid-bus")
    b.put(EH + "MCP2515-TJA1050-MODULE", "M31", "MCP2515 + TJA1050",
          {"J1-1": "~MCP_INT", "J1-2": "SPI0_SCLK", "J1-3": "SPI0_MOSI", "J1-4": "~MCP_SO", "J1-5": "SPI0_CE0", "J1-6": "GND", "J1-7": "+5V_PI", "CAN-1": "PCAN_H", "CAN-2": "PCAN_L"},
          note="pin order per module CONFIRM; SPI0. J1 (120 ohm) OPEN: Pi mid-bus, ends are Board A R20 and the far node")
    b.vpass(R, "R60", "1 k *", "~MCP_SO", "SPI0_MISO")
    b.vpass(R, "R61", "2 k *", "SPI0_MISO", "GND")
    b.vpass(R, "R62", "1 k *", "~MCP_INT", "PI_CAN_INT")
    b.vpass(R, "R63", "2 k *", "PI_CAN_INT", "GND")
    b.head("ENGINE MICROPHONE (D-044)", "I2S on the Pi; USB alternative still open")
    b.put(ANOM + "INMP441-MODULE", "M32", "INMP441", {"J1-1": "I2S_SCK", "J1-2": "I2S_WS", "J1-3": "GND", "J2-1": "I2S_SD", "J2-2": "+3V3_PI", "J2-3": "GND"})
    c = Col(s, 330, 30, 400)
    c.head("PI 5 GPIO HEADER (40 pin)", "Camera 3 on CSI via 15->22 pin adapter cable (no net)")
    pins = {"GPIO-1": "+3V3_PI", "GPIO-2": "+5V_PI", "GPIO-4": "+5V_PI", "GPIO-3": "PI_I2C_SDA", "GPIO-5": "PI_I2C_SCL", "GPIO-19": "SPI0_MOSI", "GPIO-21": "SPI0_MISO",
            "GPIO-23": "SPI0_SCLK", "GPIO-24": "SPI0_CE0", "GPIO-22": "PI_CAN_INT", "GPIO-12": "I2S_SCK", "GPIO-35": "I2S_WS", "GPIO-38": "I2S_SD"}
    for g in (6, 9, 14, 20, 25, 30, 34, 39):
        pins["GPIO-%d" % g] = "GND"
    c.put(EH + "RASPBERRY-PI-5", "U20", "Raspberry Pi 5", pins, note="powered through GPIO 5 V: bypasses the PD polyfuse (CONFIRM)")
    s.text("Optional Raspberry Pi AI HAT+ (Hailo-8L/8, procurement 3B): plugs on the GPIO header and the PCIe FFC; no new nets here, but it occupies the header and raises the stack: the mezzanine needs its own power/CAN wiring then (CONFIRM).", 12.7, 400.0, 1.27)
    s.text("GPIO pin 22 = GPIO25 (INT, overlay value CONFIRM). MCP2515 SO/INT through 1k/2k dividers; switch to 74LVC1T45 if edges are slow.", 12.7, 395.0, 1.27)
    fin(s)
    return s


# ================================================================== S0 system overview
def s0(lib, P):
    from kicad_sch import Inst
    s = mk(lib, *P, "S0 System", "moto-bike S0 - System overview", ["Enclosures and cables of the whole platform (hardware-integration 3.4, G/P cable table)",
                                                                       "Cable names G1..G6, P1, C1 as in hardware-integration.md (G7 = PTT, PROPOSAL); details on S1-S5"])
    banner(s, "S0  SYSTEM OVERVIEW  (all boxes, cables and buses)",
           "One line = one cable group. Box contents: BOX1 = Nucleo-H743 + Board A + Board B (S1-S3), BOX2 = NUCLEO-G474RE + C1-IO (S4), BOX3 = C1-IMU, BOX4 = C2, BOX5 = Raspberry Pi 5 (S5).")
    pos = {"SYS_BIKE_INPUTS": (60, 60), "SYS_MAIN_BOX": (190, 60), "SYS_SAFETY_BOX": (330, 60), "SYS_BIKE_OUTPUTS": (480, 60),
           "SYS_C1_IMU_BOX": (330, 190), "SYS_C2_BOX": (190, 190), "SYS_PI_BOX": (190, 260)}
    refs = {"SYS_BIKE_INPUTS": "BIKE1", "SYS_MAIN_BOX": "BOX1", "SYS_SAFETY_BOX": "BOX2", "SYS_BIKE_OUTPUTS": "BIKE2",
            "SYS_C1_IMU_BOX": "BOX3", "SYS_C2_BOX": "BOX4", "SYS_PI_BOX": "BOX5"}
    titles = {"SYS_BIKE_INPUTS": "BIKE: sensors, DLC, battery/ignition", "SYS_MAIN_BOX": "MAIN BOX (H743 + Board A + Board B)", "SYS_SAFETY_BOX": "SAFETY BOX (G474 + C1-IO)",
              "SYS_BIKE_OUTPUTS": "BIKE: warning + immobilizer loom", "SYS_C1_IMU_BOX": "C1-IMU BOX (frame, near centre of mass)", "SYS_C2_BOX": "C2 BOX (frame, near centre of mass)",
              "SYS_PI_BOX": "Pi 5 BOX"}
    insts = {}
    for name, (x, y) in pos.items():
        pref, items, w = BLOCKS[name]
        i = s.add(BL + name, refs[name], titles[name], round(x - x % 1.27, 2), round(y - y % 1.27, 2), 0)
        insts[name] = (i, items)

    def pin(name, text, right):
        i, items = insts[name]
        for k, it in enumerate(items):
            if it[0] == text and (len(it) == 3) == right:
                return i.pin(k + 1)
        raise KeyError((name, text))

    links = [("SYS_BIKE_INPUTS", "G1 +12V_IGN (fused)", "SYS_MAIN_BOX", "G1 +12V_IGN"), ("SYS_BIKE_INPUTS", "G1 GND", "SYS_MAIN_BOX", "G1 GND"),
             ("SYS_BIKE_INPUTS", "G2 DLC VCAN_H", "SYS_MAIN_BOX", "G2 VCAN_H"), ("SYS_BIKE_INPUTS", "G2 DLC VCAN_L", "SYS_MAIN_BOX", "G2 VCAN_L"),
             ("SYS_BIKE_INPUTS", "G2 DLC GND", "SYS_MAIN_BOX", "G2 GND"), ("SYS_BIKE_INPUTS", "G6f ADXL x2 SPI+CS", "SYS_MAIN_BOX", "G6f ADXL"),
             ("SYS_BIKE_INPUTS", "G6f EGT probe", "SYS_MAIN_BOX", "G6f EGT"), ("SYS_BIKE_INPUTS", "G6f NTC x5", "SYS_MAIN_BOX", "G6f NTC"),
             ("SYS_BIKE_INPUTS", "G6f ACS758 (starter cable)", "SYS_MAIN_BOX", "G6f ACS758"), ("SYS_BIKE_INPUTS", "G6f LJ12A3 F+R", "SYS_MAIN_BOX", "G6f WHEEL"),
             ("SYS_BIKE_INPUTS", "G6f spark clip", "SYS_MAIN_BOX", "G6f SPARK"), ("SYS_BIKE_INPUTS", "G6 12 V taps (not before Q-031)", "SYS_MAIN_BOX", "G6 TAP"),
             ("SYS_BIKE_INPUTS", "G7 PTT button (PROPOSAL)", "SYS_MAIN_BOX", "G7 PTT button (PROPOSAL)"),
             ("SYS_MAIN_BOX", "G3 PCAN_H", "SYS_SAFETY_BOX", "G3 PCAN_H"), ("SYS_MAIN_BOX", "G3 PCAN_L", "SYS_SAFETY_BOX", "G3 PCAN_L"),
             ("SYS_MAIN_BOX", "C1 +12V_C1", "SYS_SAFETY_BOX", "C1 +12V_C1"), ("SYS_MAIN_BOX", "C1 +5V", "SYS_SAFETY_BOX", "C1 +5V"), ("SYS_MAIN_BOX", "C1 GND", "SYS_SAFETY_BOX", "C1 GND"),
             ("SYS_MAIN_BOX", "G5 +12V_C2", "SYS_C2_BOX", "G5 +12V_C2"), ("SYS_MAIN_BOX", "G5 I2C_M7_SDA", "SYS_C2_BOX", "G5 I2C_M7_SDA"),
             ("SYS_MAIN_BOX", "G5 I2C_M7_SCL", "SYS_C2_BOX", "G5 I2C_M7_SCL"), ("SYS_MAIN_BOX", "G5 GND", "SYS_C2_BOX", "G5 GND"),
             ("SYS_MAIN_BOX", "P1 +12V_PI", "SYS_PI_BOX", "P1 +12V_PI"), ("SYS_MAIN_BOX", "P1 GND", "SYS_PI_BOX", "P1 GND"),
             ("SYS_MAIN_BOX", "G3 PCAN_H", "SYS_PI_BOX", "G3 PCAN_H"), ("SYS_MAIN_BOX", "G3 PCAN_L", "SYS_PI_BOX", "G3 PCAN_L"),
             ("SYS_SAFETY_BOX", "G4 SPI_SAFETY + CS + INT", "SYS_C1_IMU_BOX", "G4 SPI_SAFETY + CS + INT"), ("SYS_SAFETY_BOX", "G4 +12V_C1", "SYS_C1_IMU_BOX", "G4 +12V_C1"),
             ("SYS_SAFETY_BOX", "G4 GND", "SYS_C1_IMU_BOX", "G4 GND")]
    for t in ("radar L UART+5V", "radar R UART+5V", "ring L DIN+5V_RING", "ring R DIN+5V_RING", "mirror LED L/R"):
        links.append(("SYS_SAFETY_BOX", t, "SYS_BIKE_OUTPUTS", t))
    links += [("SYS_SAFETY_BOX", "IND_L tap", "SYS_BIKE_OUTPUTS", "IND_L tap (not cut)"), ("SYS_SAFETY_BOX", "IND_R tap", "SYS_BIKE_OUTPUTS", "IND_R tap (not cut)"),
              ("SYS_SAFETY_BOX", "starter relay coil circuit", "SYS_BIKE_OUTPUTS", "starter relay coil (+ hidden bypass)")]
    for n, (a, ta, b, tb) in enumerate(links):
        pa = pin(a, ta, True)
        pb = pin(b, tb, False)
        xm = round(pa[0] + 6.35 + (n % 9) * 2.54, 2)
        if pb[0] >= pa[0]:
            s.wire(pa, (xm, pa[1]), (xm, pb[1]), pb)
        else:   # target lies left/below: drop straight down on a free lane, then run left
            s.wire(pa, (xm, pa[1]), (xm, pb[1] - 0.0), pb)
        s.label(ta.split(" ", 1)[1] if ta[0] in "GPC" and " " in ta else ta, pa[0] + 1.0, pa[1], 0, "left bottom")
    rows = [("G1", "bike harness > Board A", "2: +12V_IGN, GND", "22 AWG silicone, twisted", "in-line blade fuse holder (<= ~15 cm from the tap); 5.0 mm screw terminal", "ground to the battery negative, never the chassis"),
            ("G2", "DLC Y-cable > Board A (SN65 #1)", "3: VCAN_H, VCAN_L, GND", "FLRY-B twisted pair + GND", "Honda DLC adapter > 3.81 mm pluggable", "< 50 cm total stub, never terminated"),
            ("G3", "Board A (SN65 #2) > platform bus", "2 (+GND): PCAN_H, PCAN_L", "FLRY-B twisted pair", "3.81 mm pluggable; Deutsch DT 2-pin at the wall", "120 ohm only at both bus ends"),
            ("G4", "C1-IO > C1-IMU box", "8: SPI_SAFETY_SCK/MOSI/MISO, CS_IMU_SAFETY, IMU_INT_SAFETY, +12V_C1, GND, spare", "LiYCY 8x0.22 shielded", "Deutsch DT 8-pin", "<= ~30 cm; shield to GND at the main box only"),
            ("G5", "Board A > C2 box", "4-6: I2C_M7_SDA, SCL, +12V_C2 (or +3V3_C2), GND", "LiYCY 4/6x0.22 shielded", "Deutsch DT 4/6-pin", "<= ~30 cm; longer: PCA9615"),
            ("G6d", "rear indicator feeds > C1-IO", "2 each: IND_L / IND_R 12 V, return", "22 AWG", "harness tap connector (not a cut)", "PC817 input, R for >= 16 V, reverse diode"),
            ("G6f", "Board B > chassis sensors", "ADXL x2 (6 core each), EGT probe (2), NTC x3-5 (2 each), ACS758 (3), LJ12A3 x2 (3 each), spark clip (2)", "LiYCY 4/6x0.22 digital, twisted pairs analog", "Deutsch DT per sensor box", ">= 15 cm from coil / HT lead; ferrite before the gland"),
            ("G7", "handlebar PTT button > ESP32-S3 (conn node)", "2: PTT_SW, GND (PROPOSAL)", "22 AWG twisted pair", "waterproof 2-pin (PROPOSAL)", "PROPOSAL: not in hardware-integration 3.4; NO contact to GND"),
            ("P1", "Board A > Pi 5 box", "2: +12V_PI (own fuse), GND", "22 AWG twisted", "Deutsch DT 2-pin", "HCW-P715 inside the Pi box")]
    s.text("CABLE SCHEDULE (hardware-integration.md 3.4)", 12.7, 300.0, 2.0, True)
    for i, r in enumerate(rows):
        s.text("%-4s %-34s %-60s %-34s %-52s %s" % r, 12.7, 308.0 + i * 5.0, 1.1)
    s.text("Not a wiring list: it only shows which cable group joins which enclosure. The connector types (Deutsch DT proposed), pin counts and core counts are in hardware-integration.md section 3.4.", 12.7, 395.0, 1.27)
    return s


def _skip():
    import json
    if os.environ.get("NO_ROUTE"):
        return None            # None = route nothing
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "route_skip.json")
    return set(json.load(open(p))) if os.path.exists(p) else set()


def fin(s):
    sk = _skip()
    multi = sum(1 for v in s.pending.values() if len(v) > 1)
    s.finalize_nets(skip=set(s.pending) if sk is None else sk)
    with open("/tmp/route.log", "a") as lg:
        lg.write("%s: multi-pin nets %d, wired %d\n" % (s.title, multi, len(s.routed_nets)))
    return s


def build(lib, project, root, date, rev, outdir):
    # project block library
    path = os.path.join(outdir, "moto-blocks.kicad_sym")
    open(path, "w").write(block_lib_text(BLOCKS))
    lib.paths["moto-blocks"] = path
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kicad-lib")
    lib.paths["moto-anomaly"] = os.path.join(base, "moto-anomaly.kicad_sym")
    lib.paths["moto-safety"] = os.path.join(base, "moto-safety.kicad_sym")
    lib.paths["moto-edge-hil"] = os.path.join(base, "moto-edge-hil.kicad_sym")
    lib.paths["moto-hud"] = os.path.join(base, "moto-hud.kicad_sym")
    ks = "/Applications/KiCad/KiCad.app/Contents/SharedSupport/symbols/"
    for n in ("74xx", "Isolator", "Switch", "Diode"):
        lib.paths[n] = ks + n + ".kicad_sym"
    P = (project, root, date, rev)
    return {"S0 System": ("s0-system.kicad_sch", s0(lib, P)), "S2 rt-core": ("s2-rt-core.kicad_sch", s2(lib, P)), "S3 Anomaly": ("s3-anomaly.kicad_sch", s3(lib, P)),
            "S4 Safety": ("s4-safety.kicad_sch", s4(lib, P)), "S5 Pi 5": ("s5-pi5.kicad_sch", s5(lib, P))}
