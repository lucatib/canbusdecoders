# Connectors: decoder box and radio

No official pin table for the FD-SS-01A / RP5-FD-001 was found. The [maker's page](http://www.ssinterface.com/show.php?id=733) has empty Document and Firmware tabs; its label photo shows the same software as this box, V1.13.011BYPT.

## Box, 20-pin connector (J4)

Pin 1 is GND, top left seen from the front. Odd pins on the inner row, even pins on the edge row.

| Pin | Function | Source |
|---|---|---|
| 1, 2 | GND, +12 V battery | photos, owner |
| 3, 4 | CAN-H, CAN-L | measured |
| 5, 6, 7, 8 | ILL, ACC, PARK, REVERSE outputs | track to the output stage measured, function accepted by the owner |
| 13 | through R6 to U1.44 (BOOT0) | J4.13 - R6 measured, the rest from photos |
| 15 | radio serial, direction unknown | J4.15 - R2 measured; function is a hypothesis |
| 16 | second serial candidate | web only, its track is not followed |
| 18 | joins pin 15 after R2 and R3 | J4.18 - R3 measured, the join from photos |
| 19 | input stage with Q1, other serial candidate | J4.19 - R56 measured; function is a hypothesis |
| 9, 10, 11, 12, 14, 17, 20 | unknown | - |

Serial pins reported for similar boxes (forum posts were read only as search excerpts):

| Box | Serial pins |
|---|---|
| Simple Soft for Ford, XDA user | 15 and 16, "should be" |
| Simple Soft RP5-TY-001 (Toyota), XDA | 14 to radio RX, 15 to radio TX; the other pins do not match this board |
| [Hiworld FDF2.20](https://manuals.plus/ae/1005002718903038) | 13 RX, 16 TX |
| Raise RZ-FD69 | 13 RX, 16 TX |

## Radio, 16-pin power connector

The radio is probably a YUNTX A900 (PX6, Android 10, 4+64 GB): the seller used the code A900. The numbers come from the harness drawing of the [RP5-FD-002 kit](https://manuals.plus/ae/1005002748000912); a [YUNTX Ford manual](https://manuals.plus/asin/B09QYJSGV1) lists the same 16 signals without numbers. Not checked on the real radio.

| Pin | Signal | Pin | Signal |
|---|---|---|---|
| 1 | GND | 2 | BATT |
| 3 | ACC | 4 | ILL |
| 5 | BACK (reverse) | 6 | KEY2 |
| 7 | KEY1 | 8 | ANT power |
| 9 | FR- | 10 | RL- |
| 11 | FR+ | 12 | RL+ |
| 13 | FL- | 14 | RR+ |
| 15 | FL+ | 16 | RR- |

The serial is not on this connector, so it goes to another socket of the radio, not identified.
