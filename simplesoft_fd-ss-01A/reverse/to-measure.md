# To measure with a multimeter

Board unpowered, continuity mode. U1 pin 1 is at the bottom right corner next to the dot; count counterclockwise.

| # | From | To | Why |
|---|------|----|-----|
| 1 | U1.23 | GND (U1.35) | expected VSS on a 48-pin STM32F103 pinout, the photo suggests a signal |
| 2 | U1.24 | 3.3 V (U1.36) | expected VDD, the photo suggests C3.1 and R40.1 |
| 3 | U4.5 | U1.23, then U1.24 | the track passes between C3 and R21, its end is hidden |
| 4 | U1.33 | U4.1 | CAN TX, partly hidden by EC3 |
| 5 | U1.32 | U4.4 | CAN RX, partly hidden by the text R67 |
| 6 | U1.5, U1.6 | X1.1, X1.2 | which end of the crystal, hidden under it |
| 7 | U1.7 | R88.2 | NRST and its pull-up: both tracks go under the crystal |
| 8 | U1.40 | U4.14 | followed from U1.40 to the via beside R24, then the track goes under U4 |
| 9 | U1.11 | R44.1 | followed on the photos, the end at R44 is under the silkscreen |
| 10 | R72.2 | U1.2 | **done, beeps** |
| 11 | U1.19 | R29.1, R29.2, R30.1 | the track ends under the silkscreen |
| 12 | U1.44 | R6.1, R6.2 | BOOT0, the via ends under R6 |
| 13 | C4.2 | R68.2 | the photo joins them, which would put R68 across the supply |
| 14 | D12.1 | D12.2 | diode mode, red probe on D12.2: a reading means the cathode is D12.1, as drawn; its band is not visible |
| 15 | R17.1 | U4.12, then R11.1 with U4.13 | which side of R17 and R11 is CANL and CANH |
| 16 | R18.1 | U4.10, then R19.1 with U4.9 | the photos had joined all of them, which cannot be |
| 17 | Q15.3 | R79.2, then R82.2 | the track goes under the silkscreen between the two |

## First: the 20-pin connector J4

No pin table for the FD-SS-01A (RP5-FD-001) was found; the [maker's page](http://www.ssinterface.com/show.php?id=733) has none.
Tables for related 20-pin boxes disagree. They were read in web search results, the pages themselves were not opened:

| Box | GND | BATT | CAN-H | CAN-L | Others |
|---|---|---|---|---|---|
| Simple Soft RP5-TY-001 (Toyota), [XDA post](https://xdaforums.com/t/canbox-can-decoder-reverse-engineering.4057759/) | 2 | 1 | 12 | 11 | 5 reverse out, 6 ILL out, 7 camera power, 8 park, 9 IGN, 10 ACC, 14 radio RX, 15 radio TX |
| Another post in the same forum | 1 | 9 | 2 | 10 | 11 ACC |
| [Hiworld HDF3.20](https://manuals.plus/ae/1005008880354222) | 1 | 2 | 11 | 12 | 9 ACC in, 13 UART RX, 16 UART TX |
| [Hiworld FD01.10](https://manuals.plus/ae/1005009805287629) (Ford) | 2 | 1 | 9 | 10 | |
| Raise RZ-FD69 (Ford), see `raise/raise_hardware.md` | 1 | 2 | 3 | 4 | 6 ACC, 7 brake, 8 reverse, 9 SWC1, 10 ILL, 11 SWC2, 13 UART RX, 16 UART TX |

J4 is numbered from this board, not from another box: looking into the connector from the front, pin 1 (GND) is top left,
pin 2 (+12 V) is right below it, 3 and 4 are the next column to the right, and so on up to 19 and 20.
Odd pins are the row nearer the board, even pins the row at the edge, pin 1 at the F1 end. No pin numbers are seen printed near J4.
What each pin does is taken only from this board's photos and measurements; the tables above only say where to try first.
The Simple Soft RP5-TY-001 table has 1 and 2 the other way round (1 BATT, 2 GND). If it swaps every pair, its CAN-H 12 and CAN-L 11
are pins 11 and 12 here.

**Verified by the owner on 2026-12-23: pin 1 = GND, pin 2 = +12 V (BATT).** No multimeter reading was recorded.

Read on the photos (shot `foto/board-scan-20261223-180758/front-001.png`), still to be confirmed:

- F1.1 goes to **J4.2** by a wide track.
- **J4.1** touches the large copper area beside it.
- The "GND 1, BATT 9" table is out; the ones with GND 2, BATT 1 would only count the two rows the other way round.
- J4.17 goes to a via near R3, J4.19 to the right; their other ends are not seen.
- The two CAN lines reach J4 along the board edge and end under its plastic.

Sweep all 20 pads from each point. Read ohms: a few ohms count, there may be a coil on the way.

| Step | Point | Finds | Expected, if a table is right |
|---|---|---|---|
| A | U4.13 | CAN-H | done: pin 3 |
| B | U4.12 | CAN-L | done: pin 4 |

Both steps are marked on the photo in [measure-can.png](measure-can.png).

Readings so far (2026-12-23): **U4.13 - J4.11 does not beep**; **U4.13 - J4.3 beeps: pin 3 is CAN-H**; **U4.12 - J4.4 beeps: pin 4 is CAN-L** (both in the model as measured).

**R75.1 - J4.7 beeps** (the right end of R75 seen from the back): pin 7 goes through R75, 100 ohm, most likely to Q14. Its function is not known yet;
the other end, R75.2, beeps with none of pins 5-20, so it stays on the board (Q14.3 is the first guess).

**D16.1 - J4.5 beeps** and **D17.1 - J4.6 beeps** and **D15.1 - J4.8 beeps** (right pads, band side).

**R3.2 beeps with none of pins 9-20.**

**J4.19 - R56.1 beeps** (100 ohm, then C20: it looks like a filtered input).

Next, step F: the left ends of R6 (A), R2 (B) and R3 (C), all 100 ohm, front, against pins 9-18 and 20 of J4, marked in [measure-serial.png](measure-serial.png).
Three tracks on the back start from vias beside them (V78, V79 and one below R3) and run down to J4 (shot
`foto/board-scan-20261223-lato-sinistro/front-007.png`); **R2.1 - J4.15 beeps**; **R6.1 - J4.13 beeps**; **R3.1 does not** (the first report was a mix-up). **R3.1 - J4.18 beeps**.
The photo guesses Q4.1 - R2.1 and Q4.1 - R3.1 were removed, to be looked at again once R3.1 is clear.

Next, step G: both ends of R74 (A left, B right) and the right end of R8 (C), back, against pins 9, 10, 11, 12, 14, 16, 17 and 20, marked in [measure-last.png](measure-last.png).
**R74.2 (A) - J4.7 beeps**: R74, 100 kohm, and C27 hang on pin 7 with R75. R74.1 (B) is then most likely GND and is skipped; **R8.1 (C) - J4.17 does not beep**. R8 is beside the via where the track of J4.17 ends. One end of R74 may be GND: it would beep with J4.1.
No track is seen on the front for 9, 11, 12, 14, 16 and 20: those that beep with nothing may be not connected. On the front a track near J4.10 seems to join the large copper area.

Next, step H: J4.17 against both ends of R43, back, marked in [measure-pin17.png](measure-pin17.png). Its track seems to pass beside R8, go up to V80 and V82
and end near R43 (or at the via V85 beside U1.48).

J4 functions, guessed by comparison with the Raise RZ-FD10 / VW-NC03 20-pin connector (not measured here): 5 = ILL, 6 = ACC, 7 = PARK, 8 = REV, 13 = serial RX.
What supports it: pins 1 to 4 (GND, 12 V, CANH, CANL) are the same on both boards, and the three diodes D16, D17, D15 sit exactly on 5, 6 and 8.
The Raise functions of 5 to 8 are themselves read from photos and from the VW-NC03, and the RZ-FD69 table puts ILL on 10 instead of 5.
To confirm, box connected to the car, voltmeter from each pin to pin 1: ignition on -> 6, lights on -> 5, reverse engaged -> 8 should go to about 12 V.

Cable tables of other Raise boxes (`raise/similar_schematics.md`) agree with this: OP61 has 5 ILL, 6 ACC, 7 PARK, 8 REV, 13 RX; HD51, MZD58 and FIAT54 also have 5 ILL, 7 PARK, 8 REV.

Output stages, read on the back photos and by comparison between the three identical ones (nothing measured):

| J4 | Diode | High-side transistor | Driver | U1 pin | Guessed function |
|---|---|---|---|---|---|
| 5 | D16 | U5 | Q13, through R71 | **2 (PC13), measured**: U1.2 - R72.2 beeps | ILL |
| 6 | D17 | U8 | Q16, through R83 | **46 (PB9), measured**: U1.46 - R84.2 beeps | ACC |
| 8 | D15 | U7 | Q15, through R79 | **41 (PB5), measured**: U1.41 - R80.2 beeps | REV |
| 7 | - | - | Q14, through R75, switches to GND | 45 (PB8) | PARK |

Weakest links: U5.3 - D16.2, U8.3 - D17.2, U7.3 - D15.2 (paired only by position), Q14.3 - R75.2, and which supply feeds U5.2, U8.2 and U7.2.
The supply and ground links added on 2026-12-23 come from datasheets and part function, see the note in the model.

Second round of links from photos and datasheets (2026-12-23), the least certain ones to check first: U4.3 - U2.3 (5 V supply of the CAN chip, the track goes under EC3),
U3 pinout (1 output, 2 GND, 3 input, assumed from the 78L family), R5.1 - Q2.3 (gate drive of U6), R89.1 and R90.1 to GND.

Next, step I, diode mode, back only, marked in [measure-outputs.png](measure-outputs.png): red on U5.3 (A), black on J4.5; red on U8.3 (B), black on J4.6; red on U7.3 (C), black on J4.8.
About 0.4 to 0.7 V means the transistor feeds that pin through its diode; no reading means the pairing is wrong.
**A - J4.5: no reading**, so U5 does not feed pin 5 as guessed (link removed from the model, the table above is doubtful for 5, 6 and 8). **B - J4.5 and C - J4.5: no reading either.** So none of U5, U8 and U7 feeds pin 5 through D16.
New idea: D16, D17 and D15 are clamps, anode on GND and band on the pin. Next: diode mode, red on J4.1, black on J4.5, marked in [measure-diode-gnd.png](measure-diode-gnd.png).
**Red J4.1, black J4.5: no reading**, so D16 is not a clamp to GND either, unless the test itself is at fault. Control: red on D16.2, black on D16.1, front, marked in [measure-d16.png](measure-d16.png); it must read 0.4 to 0.7 V.
**D16 itself reads about 0.5 V**: the diode and the method are good, so the four empty readings stand: D16.2 is not on U5.3, U8.3, U7.3 or GND.
Next: black on J4.5, red swept over nine points of the same area, marked in [measure-d16-anode.png](measure-d16-anode.png): 1-2 C25, 3-4 C26, 5-6 C24, 7 U5.2, 8 U8.2, 9 U7.2.
**Point 2 (C25.2) reads about 0.5 V**: C25.2 is on D16.2, the board side of the diode of pin 5; C26 and C24 probably do the same for pins 6 and 8.
Next, continuity: U5.3 (A) with C25.2 (2), marked in [measure-a-2.png](measure-a-2.png). If it beeps, the empty reading of A was a bad contact and U5 feeds pin 5 after all.
**It beeps**: pin 5 = D16 = C25 = U5 = Q13, as in the table above; ignore the empty reading of A.
Next, diode mode: red on U8.3 (B), black on J4.6, then red on U7.3 (C), black on J4.8, marked in [measure-outputs.png](measure-outputs.png).
**B - J4.6 reads** (second try, value not given): pin 6 = D17 = U8 = Q16, as in the table. **C - J4.8 reads** too (second try): pin 8 = D15 = U7 = Q15. The three output stages are settled from the pin to the transistor; the tracks from there to U1 and the functions are still guesses.

**Accepted by the owner on 2026-12-23, without further measurements**: J4.5 ILL (PC13), J4.6 ACC (PB9), J4.7 PARK (PB8), J4.8 REV (PB5). The names are in the schematic.

GND needs no sweep any more: J4.1 is verified.

## Radio serial (hypothesis)

The earlier choice of USART2 by exclusion is withdrawn: there are vias under U1, so pins without an outward track may leave inwards.

- TX candidates: J4.15 and J4.18, joined after R2 and R3 (100 ohm each). The Q4, Q3 stage is another output driven by the MCU, its connector pin is not known.
- RX candidate: J4.19, through R56 and Q1.
- J4.13 goes through R6 to U1.44 (BOOT0): probably programming, not serial.

Useful readings: the common end of R2 and R3 against U1.12, 13, 21, 22, 30, 31, 42, 43; the Q3 collector against the J4 pins.

## Completed by deduction (2026-12-23)

42 links added from part values, position, polarity and usual circuits, confidence 0.3 to 0.5, nothing measured.

- Battery: J4.2, F1, then D1 to U3 (logic supply, EC1 in, EC5 out, L1 to the MCU) and D4 to U6.
- U6 switched side: U2 input (EC4, C9) and the sources of U5, U7, U8. Weak.
- U2 5 V output: U4.3, C10, buzzer. D12, EC2: transceiver VBAT (U4.10).
- J4.19: R56, C20, D11, R32, base of Q1, collector to R31. An input stage.
- J4.17 to R43 and Q7: weak.

Still open: C12, L2, D5, R28-R30 far ends, R24.1, R26.2, R46.1, R67.1, R9.2, R10.1, D2.2, D3.2, Q3.3, R14.1, parts of the Q5 and Q7 groups.
