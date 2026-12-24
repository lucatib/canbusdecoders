# MCU pin map for the firmware

Taken from the result of `kicad/modello/risolvi.py`. Only the "multimeter" rows are measured.
The firmware should keep these assignments in a single table, so that a wrong guess is corrected in one place.
Measure any "guessed" output before driving it.

| Pin | Function | Goes to | Certainty |
| --- | --- | --- | --- |
| 2 | MUX S0 | R3 | notes and photos |
| 3 | MUX S1 | R4 | notes and photos |
| 6 | ILL output | Q103, J2.10 | MCU side as on the VW-NC03; Q103 to J2.10 multimeter |
| 7 | ACC output | Q105, J2.6 | MCU side as on the VW-NC03; Q105 to J2.6 multimeter |
| 9 | brake or parking output | R137, Q113, Q120, R165, J2.7 | MCU side is a weak clue from the notes, alternatives 8 and 28; Q120 to J2.7 multimeter |
| 10 | LDO_CAP | C109 only | track followed |
| 11 | VDD 5 V | hole 1 | multimeter |
| 12 | VSS | ground | datasheet |
| 13 | RX from radio, not inverted | J2.13 via 100 Ω and Q119 | multimeter |
| 14 | TX to radio | J2.16 via 100 Ω | multimeter |
| 16 | Q108 chain, purpose unknown | Q109, Q110, Q108, then D3, 1k and 100 Ω to ground | guessed, alternative 15; the chain after Q108 is measured and reaches no connector pin tried |
| 17 | CAN RX | SIT1044T 4 | multimeter |
| 18 | CAN TX | SIT1044T 1 | multimeter |
| 21 | CAN standby | SIT1044T 8 | multimeter |
| 25 | Q112 stage, purpose unknown | R133, Q112, R132 | guessed, alternative 24; not J2.7 or J2.10 |
| 27 | REV output | Q101, J2.8 | MCU side as on the VW-NC03; Q101 to J2.8 multimeter |
| 28 | Q111 stage, purpose unknown | R130, Q111, R131 | guessed; parking on the VW-NC03, but Q111 does not reach J2.7 here |
| 29 | SWDIO | hole 2 | multimeter |
| 30 | SWCLK | hole 4 | multimeter |
| 31 | AVSS | hole 3 | multimeter |
| 32 | analogue input | unknown | not J2.9 or J2.11 |
| 33 | analogue input | R169 (10k), Q121, R168 (10k), then unknown | R169 is next to the track seen, the rest is guessed; J2.20 was measured to an unfitted part instead |
| 34 | analogue input | J2.15 via R171 (10k), R149 (100 Ω) | guessed, alternative 35; not J2.11 |
| 35 | analogue input | J2.19 via R172 (10k), R940 (100 Ω) | guessed, alternative 34 |
| 36 | analogue input, first steering wheel key line on the RZ-FD69 | J2.9 via 100 Ω and 1k, with 1k to 5 V in between | multimeter |
| 40 | AVDD (with 39) | 5 V | photo |
| 44 | 8 V enable | Q115, no base resistor found | guessed, alternative 45 |
| 46 | nRESET | R175, C120, hole 5 | multimeter to hole 5 |

The pin driving the buzzer is unknown.

Free or unknown: 1, 4, 5, 8, 15, 19, 20, 22-24, 26, 41-43, 45, 47, 48. Pins 45 and 47 have a visible track, so they are not really free. Pins 37 and 38 go to empty places.

VW-NC03 is the Volkswagen Raise documented in [smartgauges/canbox](https://github.com/smartgauges/canbox).
