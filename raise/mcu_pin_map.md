# MCU pin map for the firmware

Taken from the result of `kicad/modello/risolvi.py`. Only the "multimeter" rows are measured.
The firmware should keep these assignments in a single table, so that a wrong guess is corrected in one place.
Measure any "guessed" output before driving it.

| Pin | Function | Goes to | Certainty |
| --- | --- | --- | --- |
| 2 | MUX S0 | R3 | notes and photos |
| 3 | MUX S1 | R4 | notes and photos |
| 6 | ILL output | J2.5 | same as VW-NC03 |
| 7 | ACC output | J2.6 | same as VW-NC03 |
| 9 | buzzer | R137 | weak clue from the notes, alternative 8 |
| 10 | LDO_CAP | C109 | track followed |
| 11 | VDD 5 V | hole 1 | multimeter |
| 12 | VSS | ground | datasheet |
| 13 | RX from radio | J2.13 | same as VW-NC03 |
| 14 | TX to radio | J2.16 | same as VW-NC03 |
| 16 | fourth stage | J2.12 | guessed, alternative 15 |
| 17 | CAN RX | SIT1044T 4 | multimeter |
| 18 | CAN TX | SIT1044T 1 | multimeter |
| 21 | CAN standby | SIT1044T 8 | multimeter |
| 25 | output | J2.10 | guessed, alternative 24 |
| 27 | REV output | J2.8 | same as VW-NC03 |
| 28 | PARK output | J2.7 | same as VW-NC03 |
| 29 | SWDIO | hole 2 | multimeter |
| 30 | SWCLK | hole 4 | multimeter |
| 31 | AVSS | hole 3 | multimeter |
| 32 | analogue input | J2.9 via R163 (1k) | guessed, only the area of the tracks was seen, alternative 34 |
| 33 | analogue input | J2.20 via R169 (10k), Q121, R168 (10k) | R169 is next to the track seen, the rest is guessed, alternative 35 |
| 34 | analogue input | J2.11 via R162 (1k) | guessed, only the area of the tracks was seen, alternative 32 |
| 35 | analogue input | J2.15 via R171 (10k), R150 (100 Ω) | guessed, only the area of the tracks was seen, alternative 36 |
| 36 | analogue input | J2.19 via R172 (10k), R940 (100 Ω) | guessed, only the area of the tracks was seen, alternative 35 |
| 40 | AVDD (with 39) | 5 V | photo |
| 44 | 8 V enable | Q115 | guessed, alternative 45 |
| 46 | nRESET | R175, C120, hole 5 | multimeter to hole 5 |

Free or unknown: 1, 4, 5, 8, 15, 19, 20, 22-24, 26, 41-43, 45, 47, 48. Pins 45 and 47 have a visible track, so they are not really free. Pins 37 and 38 go to empty places.

VW-NC03 is the Volkswagen Raise documented in [smartgauges/canbox](https://github.com/smartgauges/canbox).
