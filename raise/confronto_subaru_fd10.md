# Confronto: Subaru OD-SBL-01 contro la nostra RZ-FD10

Schema Subaru: `../od_sbl_01/OD_SBL_01_shm.png` e `.kicad_sch`. Per la FD10 vedi `raise_hardware.md`. Confronto fatto dalla distinta e dalla figura, non dal PCB.

## Parti che ricorrono
- **Transceiver CAN con standby**: SIT1040 (famiglia del SIT1044T della FD10), STB comandato dall'MCU, 33 Ohm in serie su TXD/RXD verso l'MCU.
- **Connettore a 20 poli** (2x10) verso la radio: BATT, CANH/CANL, TXD/RXD, REV, KEY1/KEY2 (tasti volante), CAM, K-Line, uscite PBL e altro; come la FD10 (20+16 poli).
- **Uscite a 12 V**: GPIO -> 4,7k -> NPN MMBT3904 -> P-MOSFET AO3407A con 10k/100k; REV, PBL3, PBL12, PC13 sono uscite dello stesso tipo. Stessa struttura della VW-NC03 e dello stadio ipotizzato per la FD10.
- **UART**: 100 Ohm in serie su TXD e RXD, come VW-NC03.
- **SWD** a 4 pin (SWDIO, SWCLK, 3V3, GND) con pull-up da 10k, BOOT0 e reset con resistenza; la FD10 ha un header a 5 fori.
- Cicalino pilotato da NPN, polyfuse + 1N4007 in ingresso.

## Differenze
- **Alimentazione**: Subaru LM78M05 (5 V) + XC6206 (3,3 V) + L7806 a 6 V per la camera; FD10 ha 78M08 (8 V), un LDO 5 V e un "3201-50" non chiariti.
- **MCU**: Subaru STM32F103 (48 pin, ID 0x410, 24 KB nella nota); FD10 "Pocket Link B11 2056AFA", probabile Nuvoton NUC131.
- **FD10 ha in piu'**: multiplexer 3PEAK TPW4052 e due doppi operazionali JRC4558D (parte analogica/audio o tasti volante), assenti nello schema Subaru.
- **Subaru ha in piu'**: L9637D per K-Line (opzionale), 8 MHz crystal esterno.

## Cosa ne ricaviamo per la FD10
- Lo stadio uscite ACC/ILL/PARK/REV della FD10 e' probabilmente lo stesso NPN + P-MOSFET: conferma l'ipotesi del foglio KiCad.
- STB del transceiver: la Subaru lo tiene su un GPIO (STB); nella FD10 e' PC.3 (verificato), come in `fd10_radio.c`.
- I tasti volante passano da due pin analogici KEY1/KEY2; nella FD10 e' il blocco con TPW4052 e 4558, ancora da capire.
