# Uputronics GPS Expansion Board

[Home](https://pinout.xyz/) » [Boards](https://pinout.xyz/boards) » [Uputronics](https://pinout.xyz/boards#manufacturer=Uputronics) » Uputronics GPS Expansion Board

Adds location and PPS to enable precision time keeping to your Raspberry Pi.

Fitted with a RV-3028-C7 RTC.

USB-C For direct serial connection to a PC Windows/Linux/Mac (Independent of the Raspberry Pi)

Features:

- 166 dBm sensitivity, 18Hz update rate, 72 channel
- Supports up to 3 concurrent GNSS sources GPS (American) GALILEO (European) Glonass (Russian) QZSS (Japan) and BeiDou (China)
- PPS Output on fix (programmable 0.25Hz -> 10MHz)
- LED indicator on PPS
- Altitude limit 50km in flight mode
- Robust SMA connector for external antenna
- Current draw 6mA in cyclic mode up to 18mA in acquire.
- Separate RV-3028-C7 RTC
- RAW Output available from the GPS

Datasheet: [Raspberry Pi GPS/RTC Expansion Board Datasheet](https://cdn.shopify.com/s/files/1/0835/7707/8094/files/Uputronics_Raspberry_Pi_GPS_RTC_Board_Datasheet_9eec2e77-d368-45ee-acc2-be899ff1d0be.pdf?v=1736517155)

Command reference guide: [U-Blox M8 Receiver Description](https://cdn.shopify.com/s/files/1/0835/7707/8094/files/u-blox8-M8_ReceiverDescrProtSpec__UBX-13003221__Public_fba84713-56a9-46e5-a976-1ce199a1c935.pdf?v=1773174585)

## Details

- Made by [Uputronics](https://pinout.xyz/boards#manufacturer=Uputronics)
- HAT form-factor
- Needs 5v power
- Uses 5 GPIO pins
- Communication over I2C
- 0x42: Ublox M8030
- 0x52: Microcrystal RV-3028-C7 RTC
- [More Information](https://store.uputronics.com/products/raspberry-pi-gps-rtc-expansion-board)

![Uputronics GPS Expansion Board](https://pinout.xyz/resources/boards/uputronics-gps-hat.png)
