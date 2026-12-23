# Strategies for decoding a board from photos, to bring into the KiCad MCP

Collected on the Raise RZ-FD10 (263 places, 2 layers, two 4K photos). Not implemented yet. The full story is in the [procedure](procedure/README.md).

## Working order that pays off
1. **Programming**: SWD/JTAG header, from the empty holes near the MCU.
2. **Supplies**: connector, protection diode, bulk capacitor, regulators, output capacitors.
3. **Vital MCU pins from the datasheet**: VDD, VSS, AVDD, internal LDO capacitor, reset (resistor to VDD plus capacitor to ground), crystal.
4. **Bus** (CAN) and power outputs.
5. Inputs, serial, audio: last, because they are the most hypothetical.

For each vital pin the datasheet says which part *must* be there: start from the pin and look for the part, not the other way round. This is how C109 turned out to be the LDO_CAP capacitor (pin 10), after being taken for a filter.

**Crystal or resonator**: follow the two XT1 pins. If the tracks run on side by side without a 2-3 pad part and two capacitors to ground, there is no crystal and the MCU uses its internal oscillator.

## What worked
- Scale from the connector pitch, mounting holes as references to align the two sides.
- `relief` to see tracks near silkscreen and reflections, `gaps` to separate parallel bundles, `colour` for copper areas.
- Reading the route by eye on the millimetre grid, then having `propose_connections_from_photo` check it: 8 routes confirmed.
- Identical repeated stages (REV, ILL, ACC): solve one and the others follow, including the part hidden by the buzzer (R103).
- Typical values: 47k base-emitter plus 10k base, 22k plus 10k on the gate, 68+68 ohm split CAN termination, 10k/22k in differential stages.
- Electrolytic polarity: black segment = minus, chamfered silkscreen corners = plus. The two clues must agree.
- Certainty levels always kept apart: multimeter, seen in the photo, guess.
- Automatic checks: ends of one part never joined, no free pin, supplies kept separate.
- **Comparing the pads of the generated board with the pins of the model**: it found 42 rotated parts, with nets on the wrong end (`kicad/modello/allinea_rotazioni.py`).

## Missing parts
Three cases to tell apart:
- **Empty place**: pads with solder and no body. Here 89, SWD header included.
- **Hidden**: under a tall part, inferred from repeated stages (R103).
- **Census duplicate**: two names for one place. Convert the old coordinates to millimetres and look for a neighbour within 0.8 mm: C106=C104, C117=C110, C118=C201, Q117=D117, Q118=D118.

`check_board_assembly` on the generated board, against the reading by eye (which is not a measured truth): front, 21 empty places found out of 22 and no false alarm; back, 47 out of 67 and 4 false alarms (R129, R130, R133, R140). That run came before the rotations were corrected and should be repeated.

To add to the MCP: an `empty` / `fitted` / `hidden` state in the model before the board is generated, and a list of parts *expected and not found* (crystal, LDO capacitor, reset RC, decoupling).

## Brute force by elimination (`kicad/modello/risolvi.py`)
It does not look for tracks in the image: it starts from the circuit and reduces the choices. There are three kinds of freedom: which of several identical parts does a job, which way round it is fitted, which MCU pin drives what.
1. Remove unfitted parts from model, schematic and board.
2. Lock readings and followed tracks, then vital pins, supplies and bus, repeated stages, reference board.
3. Restrict by function (ADC only on ADC pins, serial only on UARTs).
4. Try every swap and reversal among identical parts, choosing the shortest copper. Lock those with a wide margin, lower the threshold, repeat.
5. Choose the rest anyway, marked as guessed, with the best alternative.

| Pass | What gets locked | Choices still open | Bits |
| --- | --- | --- | --- |
| 0 | start, fitted parts only | 155 | 560 |
| 1 | multimeter and followed tracks | 149 | 529 |
| 2 | vital MCU pins: LDO, reset, 5 V, ground | 144 | 504 |
| 3 | supplies, CAN bus and multiplexer | 129 | 445 |
| 4 | identical REV, ILL, ACC stages and reference board | 104 | 336 |
| 5 | analogue inputs: ADC pins only | 99 | 313 |
| 6 | brute force, margin of at least 6 mm | 98 | 308 |
| 7 | brute force, margin of at least 3 mm | 96 | 300 |
| 8 | brute force, margin of at least 1 mm | 51 | 133 |
| 9 | final choice (guessed) | 0 | 0 |

Check on the 24 parts already considered safe: for 21 the current position is also the shortest, the other 3 lose at most 0.3 mm. A weak check: some of those parts had been identified by proximity too.

A clue seen in the photo must be locked before the swaps: without the lock, the shortest-copper criterion had moved R169, which the notes place near the track of pin 33.

Limits: it works only if the shape of the circuit (what connects to what) is right, and the shortest copper is not always the real one. Zero degrees of freedom means "one choice made", not "verified".

For the MCP: a command that accepts known locks, computes the bits left, suggests **the reading that removes the most bits**, and propagates again after each multimeter reading. `generate_*` should drop unfitted parts and mark free pins as unused by itself; `route_board` should not rewrite the project's minimum rules.

## What did not work
- **Brute force on the image**: for each pair of pads within 5 mm, the path crossing the fewest dark gaps, three passes with 0.35, 0.6 and 1.0 mm filters. It does not separate pairs assumed joined from the two ends of one part (AUC 0.33-0.35; 0.5 = chance). No result was kept.
- Automatic track following: 195 connections, many between the two ends of the same resistor. Discarded.
- Automatic pad fitting on the back: always 0, mirrored direction.

## To fix in the MCP
1. Back side: mirror footprints and pin numbering.
2. SOT-23: accept the rotation, or the side of the single pin.
3. Never join two pins of the same two-ended part while following tracks.
4. `generate_board_from_model` draws tracks from the `.cycle.json` file even when the model discarded them, and does not draw the routes confirmed by `propose_connections_from_photo`: it should do the opposite.
5. Keep the points of confirmed routes in the model (today only the bounding box remains).
6. After generation, compare pads and model automatically and correct the rotation.
7. Bulk import of nets with a certainty level and pin names by side (left, right, top, bottom).
8. False vias from silkscreen and reflections; apparent shift of raised leads.
9. A "vital pins" step: given the MCU, list what to look for around each pin.
