# Raise RZ-FD10: from photos to schematic and layout

The complete procedure, start to finish, used to rebuild in KiCad the `FD_NE(L)05` board of the Raise RZ-FD10 CAN bus decoder. Each step says what was done, why, what came out of it and what went wrong.

> **How far to trust it.** The circuit is a reconstruction. Only the CAN, SWD, reset and a few other connections were measured with a multimeter. Most of the rest comes from the photos, from similar boards or from a reasoned choice. The tracks in the layout come from the autorouter and are **not** the original ones. Do not manufacture this board as it is.

[Back to the main README](../../README.md)

## The path at a glance

| Step | Input | Result |
| --- | --- | --- |
| [1. Photos](#1-photos) | bare board | two 4K photos, front and back, plus one in grazing light |
| [2. Chips and datasheets](#2-chips-and-datasheets) | markings | known pinouts |
| [3. Multimeter readings](#3-multimeter-readings) | doubtful points | certain connections |
| [4. Photos in millimetres](#4-photos-rectified-in-millimetres) | 4K photos | images to scale, both sides aligned |
| [5. Filters](#5-filters-to-see-the-tracks) | images to scale | readable tracks |
| [6. Census](#6-parts-census) | images | 263 places: 174 fitted, 89 empty |
| [7. Vital parts](#7-vital-parts-first) | datasheet and photos | SWD, supplies, reset, clock |
| [8. Nets](#8-the-other-nets) | repeated stages, similar schematics | model with certainty levels |
| [9. Elimination](#9-brute-force-by-elimination) | 155 open choices | no open choice |
| [10. Schematic](#10-schematic) | model | KiCad schematic |
| [11. Layout](#11-layout) | schematic and positions | KiCad board |
| [12. Checks](#12-checks) | schematic and layout | DRC, ERC, comparison with the photos |
| [13. MCP](#13-method-to-bring-into-the-mcp) | all of the above | what to automate |

## 1. Photos

![Source photos](images/01_photos.jpg)

A phone streams 4K video to the PC. The script [cattura_nitidi.py](../strumenti/cattura_nitidi.py) reads the stream and keeps the sharpest frame of each time window.

- **Why a stream and not a single shot:** move the phone first, choose later. Sharpness is measured only in the centre, where the subject is, so the background does not count.
- **Frontal light** for the tracks, **grazing light** for the markings. One of the two SOP-8 chips looked unmarked; lit from the side it reads `4558D`.
- **Comment:** few reflections and a board nearly parallel to the lens matter more than resolution. The buzzer hides some tracks and one resistor, so that area stays blind.

Originals: [front](../foto/raise_fd10_fronte_4k.jpg), [back](../foto/raise_fd10_retro_4k.jpg), [grazing light](../foto/raise_fd10_sop8_luce_radente_4k.jpg), [case label](../foto/raise_fd10_etichetta_involucro.jpg).

## 2. Chips and datasheets

| Marking | Part | Role here |
| --- | --- | --- |
| `Pocket Link B11 2056AFA` | LQFP48 MCU, compatible with the Nuvoton NUC131 | logic, CAN, serial |
| `SIT1044T` | CAN transceiver | vehicle bus |
| `W4052` | TPW4052, dual 4:1 multiplexer | audio selection |
| `4558D` (two) | dual operational amplifier | audio |
| `3201-50` | 5 V regulator | MCU and CAN |
| `78M08` | 8 V regulator | analogue section |

**Reasoning.** The two 4558D could pass for CAN transceivers because they share the same 8-pin package. The marking settled it. The MCU is rebranded: its NUC131 compatibility comes from the five SWD holes, which all match that pinout. The exact model still has to be read over SWD.

Details, in Italian: [raise_hardware.md](../raise_hardware.md).

## 3. Multimeter readings

Few readings, taken where one answer settles many questions.

| Reading | What it confirms |
| --- | --- |
| Holes 1-5 to MCU 11, 29, 31, 30, 46 | SWD header: VDD, SWDIO, ground, SWCLK, reset |
| MCU 17 and 18 to SIT1044T 4 and 1 | CAN receive and transmit |
| MCU 21 to SIT1044T 8 | CAN standby driven by firmware |
| Connector 3 and 4 to SIT1044T 7 and 6 | CANH and CANL |
| Hole 1 to SIT1044T 3 | 5 V shared by MCU and CAN |

A "no continuity" can mislead: connector contact 16 did not beep on any MCU pin, so the serial line was first drawn through transistors. In ohms it reads 100 Ω to MCU 14, a plain series resistor. When the beeper is silent, repeat the reading in ohms.

![Areas marked for the readings](images/04_measuring_notes.jpg)

*The labels inside the left picture are in Italian: 1 ground, 2 input (also the tab), 3 output 5 V. Point A on the right is a transistor collector.*

Log, in Italian: [raise_continuita.md](../raise_continuita.md).

## 4. Photos rectified in millimetres

![Rectified photos](images/02_rectified.jpg)

`prepare_board_photos` takes the four board corners (39.4 x 66.0 mm) and returns images to scale, without perspective. The scale is checked against the connector pitch, 2.0 mm.

The two sides are aligned on the through holes. From back to front: `x = 39.42 - x_back`, `y = y_back + 0.13`.

**Comment.** Every later step rests on this one. In millimetres, a via on the front can be found on the back, and each pad has a coordinate that KiCad can reuse. Tall parts (buzzer, electrolytic, connectors) look shifted by perspective, so read their pads, not their bodies.

Images: [front.png](../foto/preparate/front.png), [back.png](../foto/preparate/back.png), [back seen through the front](../foto/preparate/back-through-front.png), [scale data](../foto/preparate/board_photos.json).

## 5. Filters to see the tracks

The same area around the MCU through the four filters of `view_board_photo`. The grid is 1 mm.

![Contrast and relief filters](images/03_filters_a.jpg)
![Gaps and colour filters](images/03_filters_b.jpg)

| Filter | When to use it |
| --- | --- |
| `contrast` | first look, markings, polarity |
| `relief` | the best for following tracks near silkscreen and reflections |
| `gaps` | shows the gaps between tracks: useful in parallel bundles, useless over parts |
| `colour` | separates copper areas and low-contrast tracks |

**Method.** Read the route by eye, write its points in millimetres, then have `propose_connections_from_photo` check that there is continuous copper underneath. Eight routes passed.

![REV and ACC routes followed across both sides](images/05_routes.jpg)

*Front on the left, back mirrored on the right. Yellow: contact 8 (REV). Blue: contact 6 (ACC). Read from the photos, not measured.*

**What did not work**
- Automatic tracing: 195 connections, many between the two ends of the same resistor. All discarded.
- Brute force on the image (the best path between every pair of nearby pads, three passes): AUC 0.33-0.35, where 0.5 is chance. It cannot tell true from false.

**Lesson:** on this board the filter helps the eye, it does not replace it. Automation is good at checking a proposed route, not at inventing one.

## 6. Parts census

![Back side with many empty places](images/06_back_relief.jpg)

Each place has a designator, the value read, package, side, coordinates and state.

- **Fitted:** 174.
- **Empty places:** 89, SWD header included. They show two shiny pads with green in between. They suggest one board shared by several variants.
- **Hidden:** R103 sits under the buzzer. It is inferred: the same stage appears three times, and only this part is missing from the third.
- **Duplicates:** five names in the old census pointed to parts already counted, found by comparing coordinates.

**Reasoning.** Knowing what is *missing* narrows the problem as much as knowing what is there: tracks that end in an empty place can be ignored.

## 7. Vital parts first

For every mandatory MCU pin, the datasheet says which part *must* be there. Start from the pin and look for the part, not the other way round.

| Part | Result | Certainty |
| --- | --- | --- |
| SWD | five holes next to the MCU | multimeter |
| Supply | 12 V, diode, 100 µF, 5.1 Ω, 5 V regulator | photos |
| 8 V | 78M08 switched by a transistor (Q116) | track followed from transistor to regulator, control assumed |
| Internal LDO capacitor | C109 on pin 10 | track followed |
| Reset | R175, 47k to 5 V, and C120 to ground | pin measured, parts seen in the photos |
| Crystal | none found, not even an empty place | photos |

**Comments**
- C109 had been taken for an input filter. Asking where the capacitor required by the datasheet was put it right.
- Without a crystal the MCU almost certainly runs on its internal oscillator. Its accuracy has to be checked for CAN.
- Electrolytic polarity: the black segment marks minus, the chamfered silkscreen corners mark plus. The first reading was reversed; now both clues must agree.

## 8. The other nets

Four supports, strongest first:

1. **Repeated stages.** The REV, ILL and ACC outputs are three copies of one circuit. Solve one and the others follow.
2. **Sister board.** A third-party schematic exists for a Volkswagen Raise with the same MCU ([smartgauges/canbox](https://github.com/smartgauges/canbox)). It matches on every MCU pin measured so far, but not on the connector: here ILL leaves on contact 10, not 5. See the [comparison](../similar_schematics.md), in Italian.
3. **Typical values.** 47k and 10k around a base, 22k and 10k on a gate, two 68 Ω as split CAN termination, 10k and 22k in a differential amplifier.
4. **Proximity**, only when nothing else is available.

Every connection carries its certainty: measured, route checked, seen, guess. **The levels never mix:** a photo cannot confirm what only the multimeter can. In the schematic, a net with at least one guess ends in `?`.

## 9. Brute force by elimination

Brute force on the image had failed. The idea that worked is different: at each pass lock what has become certain and try combinations only on the rest, with fewer and fewer degrees of freedom.

There are three kinds of freedom: which of several identical parts does a given job, which way round it is fitted, and which MCU pin drives what.

| Pass | What gets locked | Open choices | Bits |
| --- | --- | --- | --- |
| 0 | start, fitted parts only | 154 | 556 |
| 1 | multimeter and followed tracks | 139 | 493 |
| 2 | vital pins: LDO, reset, 5 V, ground | 134 | 467 |
| 3 | supplies, CAN, multiplexer | 118 | 405 |
| 4 | REV, ILL, ACC stages and sister board | 80 | 249 |
| 5 | analogue inputs, ADC pins only | 77 | 236 |
| 6 | swaps with a margin of at least 6 mm | 76 | 231 |
| 7 | swaps with a margin of at least 3 mm | 74 | 223 |
| 8 | swaps with a margin of at least 1 mm | 39 | 98 |
| 9 | final choice, guessed | 0 | 0 |

Passes 6-8 try every swap and reversal among identical parts and keep the solution with the least copper. The margin is how much worse the best alternative is: when it is large, the part gets locked.

**Comments**
- **No open choice does not mean verified.** It means that one choice was made for each part. The last 39 are guesses.
- **A clue that was seen beats the automatic criterion.** In a first run, shortest copper had moved R169, which the notes place next to the track of pin 33. It is now locked before the swaps.
- **Limit.** The method swaps parts within the assumed circuit. If a stage is wrong from the start, it will not notice: that is how the receive stage and the places of R164 and R174 stayed wrong until the tracks were followed again, and how the driver of contact 7 was taken for the buzzer until it was measured.
- **Weak check.** For 27 of 30 parts already considered safe, the current position is also the shortest. Some of them, however, had been identified by proximity in the first place.

Code: [risolvi.py](../kicad/modello/risolvi.py). Result part by part, with the best alternative: [passate.json](../kicad/modello/passate.json).

## 10. Schematic

![Generated KiCad schematic](images/07_schematic.png)

Generated from the model with `generate_schematic_from_model`: 174 parts, plus the SWD header `J1` added afterwards, grouped by function and joined by net labels. Everything still to be verified is in orange. Pins without a known connection are marked as unused, but MCU pins 45 and 47 have a visible track: they are not really free.

[Schematic PDF](../kicad/modello/collegata/raise_fd10_schema.pdf) · [KiCad file](../kicad/modello/collegata/raise_fd10_foto.kicad_sch) · [MCU pin map](../mcu_pin_map.md)

## 11. Layout

![KiCad layout, red front and blue back](images/08_layout.png)

1. `generate_board_from_model` puts every footprint where the photo shows the part.
2. [allinea_rotazioni.py](../kicad/modello/allinea_rotazioni.py) compares the pads with the model. In the first round 42 parts turned out rotated, mostly on the back, with their nets on the wrong end.
3. [regole.py](../kicad/modello/regole.py) sets 0.15 mm tracks and 0.13 mm clearance.
4. Added by hand after generation: the SWD header `J1` (five measured holes, marked as not fitted) and four 4.3 mm mounting holes, measured on the scaled photo.
5. Freerouting completes the tracks: no connection left open.
6. Ground plane on both sides, joined by stitching vias. Its shape is not the original one, and which parts go to ground is still largely a guess.

Generating the board again from the model loses `J1`, the holes, the ground plane and the 3D models of the connectors and buzzer.

**Comment.** The positions are real, the tracks are not. Routes read from the photos are currently stored as connections, not as paths, so KiCad cannot redraw them. The bare metal rings around the mounting holes are not drawn.

[Layout PDF](../kicad/modello/collegata/raise_fd10_layout.pdf) · [KiCad file](../kicad/modello/collegata/raise_fd10_foto.kicad_pcb)

## 12. Checks

![Photos and KiCad side by side](images/09_comparison.jpg)

| Check | Result |
| --- | --- |
| Schematic netlist against the model | 123 nets out of 123 |
| Open connections | 0 |
| Shorts | 0 |
| DRC | 0 errors |
| ERC | 0 errors, 0 warnings |

Courtyard and silkscreen overlap checks are turned off: the real board is denser than the standard footprints allow. There are also 175 warnings about descriptive footprint fields, with no electrical effect.

**Comment.** These checks say that schematic and layout agree with each other, **not** that they match the real board. Only the multimeter can tell that.

## 13. Method to bring into the MCP

None of this is implemented yet. The full list is in [mcp_strategies.md](../mcp_strategies.md).

1. **Start from the vital pins**: given the MCU, list what to look for around each pin and report what is missing.
2. **Elimination in passes**: accept certain locks, count the choices left, suggest the reading that removes the most, and recompute after each reading.
3. **Empty places** recognised before generating, and left out of schematic, board and DRC.
4. **Real tracks**: store the points of confirmed routes and draw them.
5. **Back side**: mirror footprints and pin numbering correctly.
6. **Rotation check** run automatically after generation.
7. **Never join** the two ends of one part while tracing.
8. **Certainty always visible**, from the model to the schematic.

## Doing it again

With the prepared photos and the model [raise_fd10.json](../kicad/modello/raise_fd10.json), from the folder `raise/kicad/modello`:

1. `python risolvi.py` writes `raise_fd10_finale.json` and `passate.json`.
2. In the KiCad MCP: `generate_schematic_from_model` and `generate_board_from_model`, into an empty `collegata` folder.
3. `python regole.py`, then `route_board` with Freerouting, then `python regole.py` again, because saving rewrites the minimum rules.
4. `mark_pins_unused` on the free pins, then `run_drc` and `run_erc`.

When a new reading arrives, add it to the model as `continuity` and start again from step 1.

## CAN bus references on GitHub

- [smartgauges/canbox](https://github.com/smartgauges/canbox): open firmware for these decoders and the schematic of the sister Raise board used in step 8
- [fazerxlo/canbox-core](https://github.com/fazerxlo/canbox-core): code for NUC131-based Raise PSA decoders

The full list is in the [main README](../../README.md#can-bus-projects-on-github).
