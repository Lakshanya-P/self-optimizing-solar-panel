# Bill of Materials (Dual-Axis Hybrid Design)

Full spreadsheet with arrival times: `Solar_Tracker_BOM.xlsx`

## Electronics

| # | Part | Role | Qty | Unit | Total | Seller |
|---|---|---|---|---|---|---|
| 1 | [Adafruit ESP32-S3 Feather (4MB Flash / 2MB PSRAM)](https://www.digikey.com/en/products?mpart=5477&v=1528) | Microcontroller | 1 | $17.50 | $17.50 | DigiKey (Adafruit out of stock) |
| 2 | [Adafruit bq24074 USB/DC/Solar Charger](https://www.adafruit.com/product/4755) | Power manager | 1 | $14.95 | $14.95 | Adafruit |
| 3 | [INA219 High Side DC Current Sensor](https://www.adafruit.com/product/904) | Panel power / light sensor | 1 | $9.95 | $9.95 | Adafruit |
| 4 | [Pololu Mini MOSFET Slide Switch, LV](https://www.pololu.com/product/2810) | Servo power switch | 1 | $4.49 | $4.49 | Pololu |
| 5 | [DS3231 Precision RTC – STEMMA QT](https://www.adafruit.com/product/5188) | Real-time clock | 1 | $13.95 | $13.95 | Adafruit |
| 6 | [CR1220 3V Coin Cell](https://www.adafruit.com/product/380) | RTC backup battery | 1 | $0.95 | $0.95 | Adafruit |
| 7 | [STEMMA QT Cable – 100mm](https://www.adafruit.com/product/4210) | I2C connections | 2 | $0.95 | $1.90 | Adafruit |

## Power & Motion

| # | Part | Role | Qty | Unit | Total | Seller |
|---|---|---|---|---|---|---|
| 8 | [Voltaic 6V 2W ETFE Solar Panel](https://www.adafruit.com/product/5366) | Power source + light sensing | 1 | $20.95 | $20.95 | Adafruit |
| 9 | [3.5/1.1mm to 5.5/2.1mm DC Jack Adapter](https://www.adafruit.com/product/4287) | Panel connector | 1 | $1.50 | $1.50 | Adafruit |
| 10 | [Female DC Jack to Screw Terminal](https://www.adafruit.com/product/368) | INA219 splice (panel side) | 1 | $2.00 | $2.00 | Adafruit |
| 11 | [Male DC Plug to Screw Terminal](https://www.adafruit.com/product/369) | INA219 splice (charger side) | 1 | $2.00 | $2.00 | Adafruit |
| 12 | [LiPo Battery 3.7V 2000mAh](https://www.adafruit.com/product/2011) | Energy storage | 1 | $12.50 | $12.50 | Adafruit |
| 13 | [Mini Pan-Tilt Kit – Assembled with Micro Servos](https://www.adafruit.com/product/1967) | Dual-axis motion (2 SG90 servos) | 1 | $18.95 | $18.95 | Adafruit |

## Assembly

| # | Part | Role | Qty | Unit | Total | Seller |
|---|---|---|---|---|---|---|
| 14 | [Electrolytic Capacitor 470 µF, 10V](https://www.digikey.com/en/products/detail/rubycon/10YXJ470M6-3X11/3134010) | Servo voltage stabilizer | 1 | $1.00 | $1.00 | DigiKey |
| 15 | [10kΩ Resistor (pack of 25)](https://www.adafruit.com/product/2784) | Optional backup pull-down on load switch ON pin | 1 | $0.75 | $0.75 | Adafruit |
| 16 | [Half-size Breadboard + Jumper Wires](https://www.amazon.com/dp/B0BMFXPSVG) | Prototyping (perfboard for final) | 1 | $8.00 | $8.00 | Amazon |
| 17 | 3D-Printed Enclosure + Panel Stand (PLA), Screws | Housing + panel mount | 1 | $5.00 | $5.00 | School 3D printer / hardware store |

## Totals

| | |
|---|---|
| Parts | $136.34 |
| Shipping (Adafruit $10.00, DigiKey $6.99, Pololu ~$5.00 est.) | $21.99 |
| **Grand total** | **$158.33** |
| Per person (team of 2) | $79.17 |

**Order first:** the Pololu switch, since its stock is rationed.
