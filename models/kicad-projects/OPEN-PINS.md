# Open (unconnected) pins - generated

Source: the netlist of `moto-bike`. Every pin below carries a no-connect flag in the schematic; unused Nucleo pins are free for later functions.

Total open pins: 213
## U103 NUCLEO-H743ZI2 (S2 rt-core): 78 pins

free pin of the NUCLEO-H743 (pin plan 'free' list or board-reserved: ETH, USB, SWD, VCP, LEDs): not assigned

CN11-10 (NC), CN11-11 (PF7), CN11-12 (IOREF), CN11-13 (PA13), CN11-14 (NRST), CN11-15 (PA14), CN11-17 (PA15), CN11-18 (5V), CN11-23 (PC13), CN11-24 (VIN), CN11-25 (PC14), CN11-26 (NC), CN11-27 (PC15), CN11-29 (PH0), CN11-30 (PA1), CN11-31 (PH1), CN11-33 (VBAT), CN11-34 (PB0), CN11-36 (PC1), CN11-42 (PG2), CN11-44 (PG3), CN11-46 (PE2), CN11-47 (PE3), CN11-48 (PE4), CN11-50 (PE5), CN11-51 (PF1), CN11-53 (PF0), CN11-54 (PF8), CN11-58 (PG1), CN11-59 (PG0), CN11-61 (PE1), CN11-62 (PE6), CN11-63 (PG9), CN11-64 (PG15), CN11-65 (PG12), CN11-66 (PG10), CN11-67 (NC), CN11-68 (PG13), CN11-69 (PD9), CN11-7 (BOOT0), CN11-70 (PG11), CN11-9 (PF6), CN12-10 (PD8), CN12-12 (PA12), CN12-14 (PA11), CN12-15 (PA7), CN12-19 (PC7), CN12-21 (PA9), CN12-22 (PB2), CN12-23 (PA8), CN12-26 (PB15), CN12-28 (PB14), CN12-30 (PB13), CN12-31 (PB3), CN12-33 (PA10), CN12-34 (PC4), CN12-35 (PA2), CN12-36 (PF5), CN12-38 (PF4), CN12-4 (PC6), CN12-47 (PE10), CN12-50 (PF14), CN12-52 (PE9), CN12-53 (PE15), CN12-56 (PE11), CN12-57 (PF13), CN12-59 (PF12), CN12-6 (PC5), CN12-61 (PG14), CN12-64 (PE0), CN12-65 (PD10), CN12-66 (PG8), CN12-67 (PG7), CN12-68 (PG5), CN12-69 (PG4), CN12-7 (VREFP), CN12-70 (PG6), CN12-8 (5V_USB_STLK)

- **U106** ESP32-S3 DevKitC-1 (S2 rt-core): J1-10 IO17; J1-11 IO18; J1-12 IO8; J1-13 IO3; J1-14 IO46; J1-15 IO9; J1-16 IO10; J1-17 IO11; J1-18 IO12; J1-19 IO13; J1-20 IO14; J1-3 RST - reset line, not used; J1-6 IO6; J1-7 IO7; J1-8 IO15; J1-9 IO16; J3-10 IO38; J3-11 IO37; J3-12 IO36; J3-13 IO35; J3-14 IO0; J3-15 IO45; J3-16 IO48; J3-17 IO47; J3-18 IO21; J3-19 IO20; J3-20 IO19; J3-5 IO2; J3-6 IO42; J3-7 IO41; J3-8 IO40; J3-9 IO39
## U309 NUCLEO-G474RE (S4 Safety): 40 pins

free pin of the NUCLEO-G474 (pin plan 'free' list or board-reserved: VCP, SWD, LED, BOOT0): not assigned

CN10-10 (NC), CN10-11 (PA5), CN10-17 (PB6), CN10-21 (PA9), CN10-22 (PB2), CN10-27 (PB4), CN10-29 (PB5), CN10-3 (PB8), CN10-31 (PB3), CN10-33 (PA10), CN10-36 (NC), CN10-38 (NC), CN10-5 (PB9), CN10-7 (VREFP), CN10-8 (5V_USB_CHGR), CN7-10 (NC), CN7-11 (NC), CN7-12 (IOREF), CN7-13 (PA13), CN7-14 (NRST), CN7-15 (PA14), CN7-17 (PA15), CN7-18 (5V), CN7-21 (PB7), CN7-23 (PC13), CN7-24 (VIN), CN7-25 (PC14), CN7-26 (NC), CN7-27 (PC15), CN7-28 (PA0), CN7-29 (PF0), CN7-3 (PC12), CN7-30 (PA1), CN7-31 (PF1), CN7-32 (PA4), CN7-33 (VBAT), CN7-37 (PC3), CN7-4 (PD2), CN7-7 (BOOT0), CN7-9 (NC)

- **U312** 74HC123 (S4 Safety): 4 ~{Q}
- **U420** Raspberry Pi 5 (S5 Pi 5): GPIO-11 GPIO17; GPIO-13 GPIO27; GPIO-15 GPIO22; GPIO-16 GPIO23; GPIO-17 3V3; GPIO-18 GPIO24; GPIO-29 GPIO5; GPIO-31 GPIO6; GPIO-32 GPIO12; GPIO-33 GPIO13; GPIO-36 GPIO16; GPIO-37 GPIO26; GPIO-40 GPIO21; GPIO-7 GPIO4
- **J336** G4 cable, 8 core LiYCY (C1-IO side) (S4 Safety): 8 Pin_8
- **J337** G5 cable (Board A side), 6 core (S4 Safety): 6 Pin_6
- **K301** latching relay (S4 Safety): B-3 NC
- **M140** SIM800L (S2 rt-core): L-1 NET - SIM800L antenna status, not used; R-1 SPK-; R-2 SPK+; R-3 MIC-; R-4 MIC+; R-5 DTR; R-6 RING
- **M204** ADXL345 engine (S3 Anomaly): J1-5 INT2 - ADXL345 interrupt, not used (polled)
- **M205** ADXL345 swingarm (S3 Anomaly): J1-5 INT2 - ADXL345 interrupt, not used (polled)
- **M212** PC817 4-ch (S3 Anomaly): IN-4 IN4; OUT-5 OUT4
- **M213** VL53L1X #1 (swingarm / fork) (S3 Anomaly): J1-6 GPIO1 - VL53L1X interrupt, not used
- **M214** VL53L1X #2 (swingarm / fork) (S3 Anomaly): J1-6 GPIO1 - VL53L1X interrupt, not used
- **M215** AS5600 (0x36, magnet on the sprocket) (S3 Anomaly): J1-2 OUT - AS5600 analog output, I2C is used; J1-7 GPO - AS5600 programmable output, not used
- **M320** WS2812B ring L (S4 Safety): J1-4 DOUT
- **M321** WS2812B ring R (S4 Safety): J1-4 DOUT
- **M324** PN532 (I2C 0x24) (S4 Safety): SPI-1 SCK; SPI-2 MISO; SPI-3 MOSI; SPI-4 SS; SPI-5 VCC; SPI-6 GND; SPI-7 IRQ; SPI-8 RSTO
- **M325** MPU-6500 (G474 IMU, SPI) (S4 Safety): J1-10 FSYNC; J1-5 EDA; J1-6 ECL
- **M326** MPU-6590 marked board (C2) (S4 Safety): J1-10 FSYNC; J1-5 EDA; J1-6 ECL; J1-9 NCS
- **M430** INA226 #2 (0x40, Pi I2C) (S5 Pi 5): J1-5 ALE - INA226 alert output, not used
- **X101** DLC Y-cable end (G2) (S2 rt-core): ROW1-1 1_OEM; ROW1-2 2_J1850+; ROW1-3 3_OEM; ROW1-7 7_K_LINE; ROW1-8 8_OEM; ROW2-1 9_OEM; ROW2-2 10_J1850-; ROW2-3 11_OEM; ROW2-4 12_OEM; ROW2-5 13_OEM; ROW2-7 15_L_LINE; ROW2-8 16_BAT+
