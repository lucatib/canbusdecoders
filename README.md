# canbusdecoders

Studio delle scatolette CAN bus per autoradio Android: hardware, protocollo verso la radio e firmware alternativo. Il caso principale è la Raise RZ-FD10 per Ford.

## Dalle foto allo schema e al layout

[![Foto e ricostruzione KiCad della Raise RZ-FD10](raise/procedura/immagini/09_confronto.jpg)](raise/procedura/README.md)

**[Leggi la procedura completa](raise/procedura/README.md)**: foto, filtri, misure, ragionamenti, errori, schema, layout e metodo da portare nell'MCP KiCad.

Il circuito è una ricostruzione, in gran parte ipotesi. Le connessioni misurate col tester sono indicate come tali.

## Raise RZ-FD10

| Documento | Contenuto |
| --- | --- |
| [Procedura](raise/procedura/README.md) | dalle foto al layout, passo per passo |
| [Mappa dei piedini](raise/mappa_mcu.md) | piedini del micro per il firmware, con certezza |
| [Schema PDF](raise/kicad/modello/collegata/raise_fd10_schema.pdf) e [layout PDF](raise/kicad/modello/collegata/raise_fd10_layout.pdf) | progetto KiCad ricostruito |
| [Hardware](raise/raise_hardware.md) | chip, sigle, piedinature |
| [Misure](raise/raise_continuita.md) | prove col tester |
| [Schemi e logica Ford](raise/schemi_e_logica_ford.md) | messaggi CAN e uscite |
| [Strategie per l'MCP](raise/strategie_mcp.md) | cosa automatizzare |

## Altro

- [Scatolette di altri produttori](raise/hardware_scatolette/README.md) e [schemi simili](raise/schemi_simili/confronto.md)
- [Protocolli verso la radio](AppSeriale/Protocolli.md) e [analisi degli APK TEYES](AppSeriale/teyes_apk_analisi.md)
- [Firmware per la RZ-FD10](Firmware/raise-fd10)
