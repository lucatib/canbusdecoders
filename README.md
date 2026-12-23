# canbusdecoders

A study of the CAN bus decoders ("canbox") used with Android car radios: hardware, protocol towards the radio and alternative firmware. The main case is the Raise RZ-FD10 for Ford.

Repository: https://github.com/lucatib/canbusdecoders

![Photo of the Raise RZ-FD10 board, then its 3D reconstruction in KiCad](raise/procedure/images/00_photo_to_3d.png)

## From photos to schematic and layout

[![Photos and KiCad reconstruction of the Raise RZ-FD10](raise/procedure/images/09_comparison.jpg)](raise/procedure/README.md)

**[Read the complete procedure](raise/procedure/README.md)**: photos, filters, readings, reasoning, mistakes, schematic, layout and the method to bring into the KiCad MCP.

The circuit is a reconstruction, and most of it is still a guess. Connections measured with a multimeter are marked as such.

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

- [16PIN-BOX_32F V3.0](hc/README.md): a second decoder board, reconstruction in progress
- [Decoders from other makers](raise/hardware_scatolette/README.md) and [similar schematics](raise/schemi_simili/confronto.md) (Italian)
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
