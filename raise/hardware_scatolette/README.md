# Hardware di scatolette CAN di terzi

Raccolta del 2026-12-20. Nessuna e' Ford; servono come confronto con la RZ-FD10 (vedi `../schemi_simili/` per VW-NC03 e Volvo OD2 di smartgauges).

| Cartella / file | Scatoletta | MCU | Contenuto | Fonte |
| --- | --- | --- | --- | --- |
| `od_sbl_01/` | OD-SBL-01 (Subaru) | Geehy ARM32FEPSCBT6, ID 0x410, 24 KB flash | schema KiCad 10 (`.kicad_sch`), foto scheda, pinout, schema immagine | [Dem0nis/canbox_subaru_sj](https://github.com/Dem0nis/canbox_subaru_sj) |
| `y4019/` | Y4019 | STM32F(E)BKC6T6, ID 0x412, 32 KB flash | schema KiCad, foto, pinout | stesso repo |
| `hiworld_hardware.md` | Hiworld JPF2.10 H1N4JPF20A | Nations N32L406 (Cortex-M4), RDP livello 1 | distinta componenti, SWD, pin UART/CAN | [latonita/hiworld-custom-canbox](https://github.com/latonita/hiworld-custom-canbox) |
| `esp32_nissan_schematic.png` | scatoletta nuova ESP32-C3 | ESP32-C3 | schema (PCB e custodia 3D nel repo originale) | [aerodomigue/esp32-canbox-nissan](https://github.com/aerodomigue/esp32-canbox-nissan) |
| `vwraisecanbox_schema_esp32.jpg` | ESP32 verso radio MTK 8227L | ESP32 | schema di collegamento | [icarome/VwRaiseCanbox](https://github.com/icarome/VwRaiseCanbox) |
| `smart451_hardware.md` | Waveshare ESP32-S3-RS485-CAN | ESP32-S3 | assegnazione GPIO | [Futyka/Smart451-Waveshare-CANBOX](https://github.com/Futyka/Smart451-Waveshare-CANBOX) |
| `pajero_hardware.md` | Hiworld MT08 + amplificatore | n/d | testo in ucraino | [pyaremenko/pajero-box](https://github.com/pyaremenko/pajero-box) |

Gia' in cartella: schemi KiCad di smartgauges (VW-NC03 Raise "Pocket Link" NUC131, Volvo OD2 STM32F103C8) in `../schemi_simili/`.
Link a teardown di terzi non scaricati: [KJD-SS-GM-05](https://dan.berladyn.online/gm/canbus-decoder-kjd-ss-gm-05-2018-08-16/), [Kia canbox](http://bluemarmot.ekibox.net/en/node/112), foto nel thread XDA ["CanBox versions"](https://xdaforums.com/t/canbox-versions.3763383/).
