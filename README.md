# canbusdecoders

A study of the CAN bus decoders ("canbox") used with Android car radios: hardware, protocol towards the radio and alternative firmware. The main case is the Raise RZ-FD10 for Ford.

Repository: https://github.com/lucatib/canbusdecoders

![Photo of the Raise RZ-FD10 board, then its 3D reconstruction in KiCad](raise/procedure/images/00_photo_to_3d.png)

## From photos to schematic and layout

[![Photos and KiCad reconstruction of the Raise RZ-FD10](raise/procedure/images/09_comparison.jpg)](raise/procedure/README.md)

**[Read the complete procedure](raise/procedure/README.md)**: photos, filters, readings, reasoning, mistakes, schematic, layout and the method to bring into the KiCad MCP.

The circuit is a reconstruction, and most of it is still a guess. Connections measured with a multimeter are marked as such.

## Decoders

| Folder | Decoder | MCU | Content |
| --- | --- | --- | --- |
| [raise](raise/procedure/README.md) | Raise RZ-FD10 (Ford) | Pocket Link, compatible with NUC131 | photos, KiCad schematic and board, 3D |
| [hc_16pin-box_32f](hc_16pin-box_32f/README.md) | 16PIN-BOX_32F V3.0 | see the folder | photos, KiCad reconstruction in progress |
| [vw_nc03](vw_nc03/README.md) | Raise VW-RZ-08, board VW-NC03 (Volkswagen) | Pocket Link, drawn as NUC131 | KiCad 5 schematic, images |
| [volvo_od2](volvo_od2/README.md) | od-volvo-02 (Volvo) | STM32F103C8 | KiCad 5 schematic, images |
| [od_sbl_01](od_sbl_01/README.md) | OD-SBL-01 (Subaru) | Geehy ARM32FEPSCBT6 | KiCad schematic, photos, pinout |
| [y4019](y4019/README.md) | Y4019 | STM32F(E)BKC6T6 | KiCad schematic, photos, pinout |
| [hiworld_jpf2](hiworld_jpf2/README.md) | Hiworld JPF2.10 H1N4JPF20A | Nations N32L406 | parts list, SWD, UART and CAN pins |
| [esp32_nissan](esp32_nissan/README.md) | ESP32-C3 decoder for Nissan | ESP32-C3 | schematic |
| [vwraisecanbox](vwraisecanbox/README.md) | VwRaiseCanbox | ESP32 | wiring to the radio |
| [smart451](smart451/README.md) | Waveshare ESP32-S3-RS485-CAN | ESP32-S3 | GPIO map |
| [pajero_mt08](pajero_mt08/README.md) | Hiworld MT08 with amplifier (Pajero) | not known | notes in Ukrainian |

Only `raise` and `hc_16pin-box_32f` are rebuilt here from photos. The others come from the projects linked at the end of this page.

## Raise RZ-FD10

| Document | Content |
| --- | --- |
| [Procedure](raise/procedure/README.md) | from photos to layout, step by step |
| [MCU pin map](raise/mcu_pin_map.md) | MCU pins for the firmware, with certainty |
| [Schematic PDF](raise/kicad/modello/collegata/raise_fd10_schema.pdf) and [layout PDF](raise/kicad/modello/collegata/raise_fd10_layout.pdf) | rebuilt KiCad project |
| [Strategies for the MCP](raise/mcp_strategies.md) | what to automate |
| [Hardware](raise/raise_hardware.md) (Italian) | chips, markings, pinouts |
| [Readings](raise/raise_continuita.md) (Italian) | multimeter tests |
| [Ford schematics and logic](raise/schemi_e_logica_ford.md) (Italian) | CAN messages and outputs |

## More

- [Datasheets](datasheet/README.md) of the chips found on the boards
- [VW-NC03 and Volvo OD2 compared with the RZ-FD10](raise/similar_schematics.md) (Italian)
- Teardowns by others: [KJD-SS-GM-05](https://dan.berladyn.online/gm/canbus-decoder-kjd-ss-gm-05-2018-08-16/), [Kia canbox](http://bluemarmot.ekibox.net/en/node/112), [CanBox versions on XDA](https://xdaforums.com/t/canbox-versions.3763383/)
- [Protocols towards the radio](serial_app/Protocolli.md) and [analysis of the TEYES APKs](serial_app/teyes_apk_analisi.md) (Italian)
- [Firmware for the RZ-FD10](Firmware/raise-fd10)

## CAN bus projects on GitHub

| Project | Why it matters here |
| --- | --- |
| [smartgauges/canbox](https://github.com/smartgauges/canbox) | open canbox firmware, with the schematic of a Volkswagen Raise that uses the same MCU |
| [fazerxlo/canbox-core](https://github.com/fazerxlo/canbox-core) | code for NUC131-based Raise PSA decoders |
| [icarome/VwRaiseCanbox](https://github.com/icarome/VwRaiseCanbox) | Raise serial protocol, radio side |
| [roncapat/Ford-Fiesta-MK5-MS-CAN-bus](https://github.com/roncapat/Ford-Fiesta-MK5-MS-CAN-bus) | Ford MS-CAN messages |
| [consp/ford-can-stuff](https://github.com/consp/ford-can-stuff) | notes on Ford CAN |
| [iDoka/awesome-automotive-can-id](https://github.com/iDoka/awesome-automotive-can-id) | list of CAN ID resources |
| [gus8313/canbox](https://github.com/gus8313/canbox), [Dem0nis/canbox_subaru_sj](https://github.com/Dem0nis/canbox_subaru_sj), [latonita/hiworld-custom-canbox](https://github.com/latonita/hiworld-custom-canbox), [pyaremenko/pajero-box](https://github.com/pyaremenko/pajero-box), [Futyka/Smart451-Waveshare-CANBOX](https://github.com/Futyka/Smart451-Waveshare-CANBOX), [aerodomigue/esp32-canbox-nissan](https://github.com/aerodomigue/esp32-canbox-nissan) | other canbox projects |
