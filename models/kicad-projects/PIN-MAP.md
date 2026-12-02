# Nucleo pin map (generated)

Source: the netlist of `moto-bike` (S2 and S4). Connector tables: UM2407 Rev 6 (Nucleo-144, ST morpho CN11/CN12) and UM2505 Rev 7 (Nucleo-64, ST morpho CN7/CN10).
The signals themselves are the pin plan PROPOSALS (`h743-pin-plan.md`, `g474-pin-plan.md` v0.1): this file only adds the connector position.

Board power: H743 `+5V` -> CN11-6 (5V_EXT), JP2 on [5-6], 500 mA max. G474 `+5V` -> CN7-6 (E5V), JP5 on [5-6], 500 mA max. VIN is 7-12 V on both: the 14.4 V rail cannot feed it.

## NUCLEO-H743ZI2 (rt-core)

| Net | MCU pin | Connector pin | Check |
|---|---|---|---|
| `SD_D2` | PC10 | CN11-1 |  |
| `SD_D3` | PC11 | CN11-2 |  |
| `SD_CK` | PC12 | CN11-3 |  |
| `SD_CMD` | PD2 | CN11-4 |  |
| `EGT_DRDY` | PB7 | CN11-21 | LPUART1 RX: same, measure SB34 / SB66 / SB68 before EGT_DRDY |
| `NTC_1` | PA0 | CN11-28 |  |
| `I_BAT_SENSE` | PA4 | CN11-32 |  |
| `NTC_4` | PC2 | CN11-35 | plan says PC2_C (ADC3 pin behind an analog switch): the morpho pin is PC2, CONFIRM |
| `NTC_5` | PC3 | CN11-37 | plan says PC3_C: the morpho pin is PC3, CONFIRM |
| `NTC_3` | PC0 | CN11-38 |  |
| `CS_ADXL_ENG` | PD4 | CN11-39 |  |
| `CS_ADXL_ARM` | PD3 | CN11-40 |  |
| `UART_GPS_TX` | PD5 | CN11-41 |  |
| `UART_GPS_RX` | PD6 | CN11-43 |  |
| `SPI_M7_MOSI` | PD7 | CN11-45 |  |
| `KL15_SENSE` | PF2 | CN11-52 | PROVISIONAL (pin plan v0.2): KL15 sense |
| `VCAN_TX` | PD1 | CN11-55 | also on CN9 pin 27 (D66) |
| `ADXL_ENG_INT1` | PF9 | CN11-56 | PROVISIONAL: ADXL engine INT1 |
| `VCAN_RX` | PD0 | CN11-57 | also on CN9 pin 25 (D67) |
| `SD_D1` | PC9 | CN12-1 | SDMMC_D1: SB15 default ON, reaches CN12 (verified) |
| `SD_D0` | PC8 | CN12-2 | SDMMC_D0: SB14 default ON, reaches CN12 (verified) |
| `I2C_M7_SCL` | PB8 | CN12-3 |  |
| `I2C_M7_SDA` | PB9 | CN12-5 |  |
| `SPI_M7_SCK` | PA5 | CN12-11 |  |
| `SPI_M7_MISO` | PA6 | CN12-13 |  |
| `TAP_FAN` | PB12 | CN12-16 |  |
| `PCAN_TX` | PB6 | CN12-17 | LPUART1 TX: default VCP is USART3 (SB9/SB18 OFF), but SB8 / SB61 defaults are not printed: measure before FDCAN2_TX |
| `TAP_BRAKE` | PB11 | CN12-18 |  |
| `NTC_2` | PB1 | CN12-24 |  |
| `TAP_CLUTCH` | PB10 | CN12-25 |  |
| `EGT_FLT` | PB4 | CN12-27 |  |
| `PCAN_RX` | PB5 | CN12-29 |  |
| `V_BAT_SENSE` | PA3 | CN12-37 |  |
| `UART_GSM_TX` | PE8 | CN12-40 | PROVISIONAL (pin plan v0.2): UART7_TX for the GSM module, AF7 VERIFY in CubeMX |
| `WHEEL_F` | PD13 | CN12-41 |  |
| `ADXL_ARM_INT1` | PF10 | CN12-42 | PROVISIONAL: ADXL swingarm INT1 |
| `SPARK_IN` | PD12 | CN12-43 |  |
| `UART_GSM_RX` | PE7 | CN12-44 | PROVISIONAL (pin plan v0.2): UART7_RX for the GSM module, AF7 VERIFY in CubeMX |
| `CS_EGT` | PD11 | CN12-45 |  |
| `WHEEL_R` | PD14 | CN12-46 |  |
| `GPS_PPS` | PD15 | CN12-48 |  |
| `XSHUT_1` | PE12 | CN12-49 | PROVISIONAL (pin plan v0.2): VL53L1X #1 XSHUT |
| `GSM_RST` | PE14 | CN12-51 | PROVISIONAL (pin plan v0.2): GSM reset |
| `XSHUT_2` | PE13 | CN12-55 | PROVISIONAL (pin plan v0.2): VL53L1X #2 XSHUT |
| `HOLD` | PF3 | CN12-58 | PROVISIONAL (pin plan v0.2): HOLD |
| `C2_IMU_INT` | PF15 | CN12-60 | PROVISIONAL: C2 IMU INT |
| `INA226_ALERT` | PF11 | CN12-62 | PROVISIONAL: INA226 alert |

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

## ESP32-S3 DevKitC-1 (conn node, U106)

| Net | ESP32 pin | DevKit header pin | Check |
|---|---|---|---|
| `BIKE_TWAI_TX` | IO4 | J1-4 | TWAI TX (hardware-integration) |
| `BIKE_TWAI_RX` | IO5 | J1-5 | TWAI RX (hardware-integration) |
| `PTT` | IO1 | J3-4 | PROPOSAL: handlebar PTT input (RTC GPIO, G7 wire group PROPOSAL, not in hardware-integration 3.4) |
