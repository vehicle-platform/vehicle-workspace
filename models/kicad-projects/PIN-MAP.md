# Nucleo pin map (generated)

Source: the netlist of `moto-bike` (S2 and S4). Connector tables: UM1974 Rev 11 (Nucleo-144, ST morpho CN11/CN12) and UM2505 Rev 7 (Nucleo-64, ST morpho CN7/CN10).
The signals themselves are the pin plan PROPOSALS (`h743-pin-plan.md`, `g474-pin-plan.md` v0.1): this file only adds the connector position.

Board power: H743 `+5V` -> CN11-6 (E5V), JP3 on [1-2], 500 mA max. G474 `+5V` -> CN7-6 (E5V), JP5 on [5-6], 500 mA max. VIN is 7-12 V on both: the 14.4 V rail cannot feed it.

## NUCLEO-H743ZI (rt-core)

| Net | MCU pin | Connector pin | Check |
|---|---|---|---|
| `SD_D2` | PC10 | CN11-1 |  |
| `SD_D3` | PC11 | CN11-2 |  |
| `SD_CK` | PC12 | CN11-3 |  |
| `SD_CMD` | PD2 | CN11-4 |  |
| `NTC_1` | PA0 | CN11-28 | B1 is on PA0 only with SB180 ON / SB173 OFF (um1974.txt:979-980, 1344); default PC13: CONFIRM SB180 OFF. SB179 only routes PA0 to Zio CN10-29 |
| `I_BAT_SENSE` | PA4 | CN11-32 |  |
| `NTC_4` | PC2 | CN11-35 | plan says PC2_C (ADC3 pin behind an analog switch): Table 21 names the morpho pin PC2 (um1974.txt:3215), CONFIRM |
| `NTC_5` | PC3 | CN11-37 | plan says PC3_C: the morpho pin is PC3 (um1974.txt:3216), CONFIRM |
| `NTC_3` | PC0 | CN11-38 |  |
| `CS_ADXL_ENG` | PD4 | CN11-39 |  |
| `CS_ADXL_ARM` | PD3 | CN11-40 |  |
| `UART_GPS_TX` | PD5 | CN11-41 |  |
| `UART_GPS_RX` | PD6 | CN11-43 |  |
| `SPI_M7_MOSI` | PD7 | CN11-45 |  |
| `KL15_SENSE` | PF2 | CN11-52 | PROVISIONAL (pin plan v0.3): KL15 sense |
| `VCAN_TX` | PD1 | CN11-55 | FDCAN1_TX, also on CN9 pin 27 (D66) |
| `ADXL_ENG_INT1` | PF9 | CN11-56 | PROVISIONAL: ADXL engine INT1 (EXTI 9) |
| `VCAN_RX` | PD0 | CN11-57 | FDCAN1_RX, also on CN9 pin 25 (D67, um1974.txt:3043) |
| `EGT_DRDY` | PG0 | CN11-59 | PROVISIONAL (replaces PB7): CN11-59, Zio CN9-29 D65 I/O (um1974.txt:3046), no SB, EXTI line 0 (no other EXTI input on line 0) |
| `SD_D1` | PC9 | CN12-1 | SDMMC_D1: SB117 default ON, reaches CN12 (um1974.txt:1282-1284) |
| `SD_D0` | PC8 | CN12-2 | SDMMC_D0: SB116 default ON, reaches CN12 (um1974.txt:1282-1284) |
| `I2C_M7_SCL` | PB8 | CN12-3 | I2C1_SCL; on Zio A5 only if SB143 ON (um1974.txt:1367); morpho pin is direct |
| `I2C_M7_SDA` | PB9 | CN12-5 | I2C1_SDA; on Zio A4 only if SB138 ON (um1974.txt:1367); morpho pin is direct |
| `SPI_M7_SCK` | PA5 | CN12-11 | LD1 sits on PA5 only with SB119 ON / SB120 OFF (um1974.txt:954-955, 1288); the first-listed default is PB0: CONFIRM SB119 is OFF on the board |
| `SPI_M7_MISO` | PA6 | CN12-13 |  |
| `TAP_FAN` | PB12 | CN12-16 |  |
| `PCAN_TX` | PB6 | CN12-17 | MB1137: no VCP / LPUART1 on PB6 (VCP is USART3 PD8/PD9, um1974.txt:1069-1075); Zio QSPI_CS D26 only (um1974.txt:3115): free |
| `TAP_BRAKE` | PB11 | CN12-18 |  |
| `NTC_2` | PB1 | CN12-24 |  |
| `TAP_CLUTCH` | PB10 | CN12-25 |  |
| `EGT_FLT` | PB4 | CN12-27 |  |
| `PCAN_RX` | PB5 | CN12-29 | FDCAN2_RX; on Zio D11 only if SB122 ON (um1974.txt:1300); morpho pin is direct |
| `V_BAT_SENSE` | PA3 | CN12-37 |  |
| `UART_GSM_TX` | PE8 | CN12-40 | PROVISIONAL (pin plan v0.3): UART7_TX for the GSM module, AF7 VERIFY in CubeMX |
| `WHEEL_F` | PD13 | CN12-41 |  |
| `ADXL_ARM_INT1` | PF10 | CN12-42 | PROVISIONAL: ADXL swingarm INT1 (EXTI 10); Zio A5 only via SB157 (um1974.txt:1356) |
| `SPARK_IN` | PD12 | CN12-43 |  |
| `UART_GSM_RX` | PE7 | CN12-44 | PROVISIONAL (pin plan v0.3): UART7_RX for the GSM module, AF7 VERIFY in CubeMX |
| `CS_EGT` | PD11 | CN12-45 |  |
| `WHEEL_R` | PD14 | CN12-46 |  |
| `GPS_PPS` | PD15 | CN12-48 |  |
| `XSHUT_1` | PE12 | CN12-49 | PROVISIONAL (pin plan v0.3): VL53L1X #1 XSHUT |
| `GSM_RST` | PE14 | CN12-51 | PROVISIONAL (pin plan v0.3): GSM reset |
| `XSHUT_2` | PE13 | CN12-55 | PROVISIONAL (pin plan v0.3): VL53L1X #2 XSHUT |
| `HOLD` | PF3 | CN12-58 | PROVISIONAL (pin plan v0.3): HOLD |
| `C2_IMU_INT` | PF15 | CN12-60 | PROVISIONAL: C2 IMU INT (EXTI 15) |
| `INA226_ALERT` | PF11 | CN12-62 | PROVISIONAL: INA226 alert (EXTI 11) |

## NUCLEO-G474RE (safety MCU)

| Net | MCU pin | Connector pin | Check |
|---|---|---|---|
| `I2C_SAFETY_SDA` | PC9 | CN10-1 |  |
| `I2C_SAFETY_SCL` | PC8 | CN10-2 |  |
| `LED_RING_L_DIN` | PC6 | CN10-4 |  |
| `IMMO_RESET` | PC5 | CN10-6 |  |
| `G_PCAN_TX` | PA12 | CN10-12 | morpho only (no Arduino header) |
| `PIN_IN_1` | PA6 | CN10-13 |  |
| `G_PCAN_RX` | PA11 | CN10-14 | morpho only (no Arduino header) |
| `PIN_IN_2` | PA7 | CN10-15 |  |
| `CS_IMU_SAFETY` | PB12 | CN10-16 |  |
| `UART_RAD_L_RX` | PB11 | CN10-18 |  |
| `LED_RING_R_DIN` | PC7 | CN10-19 |  |
| `IMU_INT_SAFETY` | PA8 | CN10-23 |  |
| `MIRROR_LED_R` | PB1 | CN10-24 |  |
| `UART_RAD_L_TX` | PB10 | CN10-25 |  |
| `SPI_SAFETY_MOSI` | PB15 | CN10-26 |  |
| `SPI_SAFETY_MISO` | PB14 | CN10-28 |  |
| `SPI_SAFETY_SCK` | PB13 | CN10-30 |  |
| `IMMO_SET` | PC4 | CN10-34 |  |
| `PC4-PadCN10-35)` | PA2/PC4 | CN10-35 |  |
| `PC5-PadCN10-37)` | PA3/PC5 | CN10-37 |  |
| `UART_RAD_R_TX` | PC10 | CN7-1 |  |
| `UART_RAD_R_RX` | PC11 | CN7-2 |  |
| `MIRROR_LED_L` | PB0 | CN7-34 |  |
| `DEADMAN_KICK` | PC2 | CN7-35 |  |
| `IND_R` | PC1/PB9 | CN7-36 | shares CN7-36 with PB9 through a solder bridge: check SBs |
| `IND_L` | PC0/PA15 | CN7-38 | shares CN7-38 with PA15 through a solder bridge: check SBs |

## MB1137 default-function checks (UM1974 Rev 11)

| Pin | Board function on MB1137 | Used here? | Source |
|---|---|---|---|
| PB7 | LD2 (blue user LED) through SB139 | **was EGT_DRDY, moved to PG0** (PROVISIONAL); alternative: open SB139 | um1974.txt:956, 1292 |
| PB0, PB14 | LD1 green (SB120), LD3 red (SB118) | no | um1974.txt:954-957, 1288-1294 |
| PE1 | free on MB1137 (it is LD2 on the ZI2) | no | um1974.txt:3228 (Table 21 CN11-61) |
| PC13 | B1 USER (SB173) | no | um1974.txt:979 |
| PD8, PD9 | USART3 VCP: SB5/SB6 ON or morpho SB7/SB4 (Table 9 and Table 12 text disagree on the default) | no | um1974.txt:1063-1075 |
| PA9, PA10, PA11, PA12, PG6, PG7, PA8 | USB OTG FS: SB127 / SB125 / SB133 / SB132 / SB187, JP4 | no (PA10 is NOT free while SB125 is ON) | um1974.txt:1121-1160 |
| PA1, PA2, PC1, PC4, PC5, PG11, PG13 | Ethernet RMII (SB13, SB160, SB164, SB178, SB181, SB183, SB182); must not be used on morpho/Zio while ON | no | um1974.txt:1189-1213, 1374-1380 |
| PA7, PB13 | Ethernet RMII_DV / TXD1 only with JP6 / JP7 ON | no | um1974.txt:1192, 1213 |
| PA13, PA14, PB3 | SWD / SWO (SB110) | no | um1974.txt:1258, 3254-3256 |
| PH0, PH1 | HSE: ST-LINK MCO 8 MHz on PH0 by default (SB148 OFF, SB112 + SB149 ON, SB8/SB9 OFF) | no | um1974.txt:1007-1013 |
| PC14, PC15 | LSE crystal X2 (SB144/SB145 OFF by default) | no | um1974.txt:1043-1056, 1311 |
| CN11 / CN12 | male pin headers are **not fitted by default** (OFF): solder them or use Zio | all rows above | um1974.txt:3173 |

## ESP32-S3 DevKitC-1 (conn node, U106)

| Net | ESP32 pin | DevKit header pin | Check |
|---|---|---|---|
| `BIKE_TWAI_TX` | IO4 | J1-4 | TWAI TX (hardware-integration) |
| `BIKE_TWAI_RX` | IO5 | J1-5 | TWAI RX (hardware-integration) |
| `PTT` | IO1 | J3-4 | PROPOSAL: handlebar PTT input (RTC GPIO, G7 wire group PROPOSAL, not in hardware-integration 3.4) |
