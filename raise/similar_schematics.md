# Schemi di scatolette simili e confronto con la RZ-FD10

Fonte: [smartgauges/canbox](https://github.com/smartgauges/canbox), commit `ceb88f6`. Schemi ricavati da terzi, non documenti Raise. Sorgenti e binari in `../Firmware/smartgauges_canbox/`.

| Cartella | Scatoletta | MCU | Note |
| --- | --- | --- | --- |
| `../vw_nc03/` | Raise VW-RZ-08, HW VW-NC03 (2017.12.01) | "Pocket Link", disegnato come NUC131LxxAE | stessa famiglia della nostra |
| `../volvo_od2/` | od-volvo-02, non Raise | STM32F103C8 | stessa filosofia: 7805 + 3,3 V, cicalino, SWC1/SWC2 |

I PDF sono la copia di `sch.jpg`. L'esportazione da KiCad 10 dei `.sch` (formato KiCad 5) via riga di comando perde i simboli: per modificarli aprirli e salvarli dall'editor.

## VW-NC03 contro RZ-FD10
Per i contatti presenti nella vecchia netlist, numerazione del connettore presa da `vw_nc03.net`. In `vw_nc03.sch` (e nel PDF) ogni coppia e' scambiata (1-2, 3-4, ...), a parita' di segnali. La nostra numerazione misurata coincide con il `.net`.

| Segnale | VW-NC03 (MCU / connettore) | RZ-FD10 |
| --- | --- | --- |
| GND, 12 V | 1, 2 | 1, 2 misurati |
| CANH, CANL | 3, 4 | 3, 4 misurati |
| CAN RXD, TXD | MCU 17, 18 | misurati, uguali |
| CAN standby | MCU 21 (PC3) | misurato, uguale |
| SWDIO, SWCLK | MCU 29, 30; fori 2, 4 nel `.sch` (invertiti in `.net`, `sch.jpg` e PDF) | misurati, uguali al `.sch` |
| nRESET | MCU 46, foro 5 | misurato, uguale |
| RXD dalla radio | MCU 13 (PB0), connettore 13 | misurato, uguale |
| TXD verso la radio | MCU 14 (PB1), connettore 16, con 100 Ohm in serie | misurato, uguale |
| ACC | MCU 7 (PA8), connettore 6 | connettore 6 misurato fino a Q105, MCU da misurare |
| ILL | MCU 6 (PA9), connettore 5 | connettore 10 su Q103 (come ILL della RZ-FD69), connettore 5 sul ponticello R155, separato dal 10 (misurato): da trovare chi lo pilota; MCU da misurare |
| Parking | MCU 28 (PA12), connettore 7 | connettore 7 misurato fino a Q120 attraverso R165, MCU da misurare |
| Retromarcia | MCU 27 (PA13), connettore 8 | connettore 8 misurato fino a Q101, MCU da misurare |

Uscite 12 V della VW-NC03: GPIO -> 10k -> NPN -> 10k -> gate di un P-MOSFET (1 = G, 2 = S a 12 V, 3 = D uscita). 22k tra gate e 12 V, 100 nF tra gate e uscita, 47k tra uscita e massa. Nello schema della RZ-FD10 gli stadi REV, ILL e ACC seguono questo disegno come ipotesi.

Seriale: TXD ha 100 Ohm in serie e RXD passa da uno stadio a transistor con l'emettitore sull'ingresso, che non inverte: il simbolo e' un NPN, ma con quei collegamenti funziona solo un PNP. Lo stadio Q119 della RZ-FD10 e' ricostruito allo stesso modo.

La VW-NC03 non ha operazionali, multiplexer ne' 78M08: per quella parte audio non c'e' ancora uno schema di riferimento.

## Firmware
- `vw_nc03.bin`: firmware alternativo con sorgenti, non l'originale Raise. Profili per altre auto, non Ford. Non provato sulla nostra scheda.
- `volvo_od2/volvo_od_02_v5.bin`: binario senza documentazione; forse l'originale, non verificato.
- [fazerxlo/canbox-core](https://github.com/fazerxlo/canbox-core): codice per Raise PSA con NUC131. Riferisce che le Raise escono con la lettura bloccata (`CONFIG0` bit 1 = 0, la flash si legge `0xFFFFFFFF`). Lo sblocco cancella tutto, quindi il firmware originale si perde.

## Standby e blocco del bus
Nel firmware alternativo, dopo circa 10 s senza messaggi CAN, `hw_can_sleep()` spegne il CAN, alza STB e mette l'MCU in power-down. E' un esempio da seguire per il problema ad auto chiusa.


## Ulteriori confronti delle uscite

Tabelle di cablaggio consultate sul web. Sono trascrizioni commerciali, senza verifica delle immagini originali. Non documentano i GPIO Ford.

| Modello | Poli | 5 | 6 | 7 | 8 | 10 | RX / TX lato decoder |
|---|---:|---|---|---|---|---|---|
| [OP61](https://manuals.plus/ae/1005010171765045) | 20 | ILL | ACC | PARK | REV | NC | 13 / 14 e 16 indicati TX |
| [HD51](https://manuals.plus/ae/1005010437718351) | 20 | ILL | SWC-A | PARK | REV | SWC-B | 13 / 16 |
| [MZD58](https://manuals.plus/ae/1005010069534774) | 20 | ILL | NC | PARK | REV | alimentazione camera | 13 / 14 |
| [FIAT54](https://manuals.plus/ae/1005011770849670) | 16 | ILL | ACC | PARK | REV | NC | 13 / 16 |

Il modello FIAT ha un connettore diverso. OP61 e HD51 differiscono anche sulle linee CAN. Queste tabelle mettono ILL su J2.5, ma sulla FD10 lo stadio di Q103 esce su J2.10 (misurato), come sulla [FD69](https://manuals.plus/ae/1005010415809657). Le due reti devono restare separate. La ricorrenza di PARK e REV non conferma la polarità sulla FD10.

### Correzione della provenienza e stadio PARK

Il file vw_nc03.net lascia isolati U2.27, U2.28 e J1.7. Per i GPIO di retromarcia e freno fanno fede le etichette reverse e parking nel [sorgente KiCad](../vw_nc03/vw_nc03.sch) e la [libreria](../vw_nc03/vw_nc03-cache.lib), con la numerazione FD10 riportata secondo J2. Non usare il file .net per ricostruire questi due stadi.

Sulla FD10 J2.7 esce invece da Q120 attraverso R165 (misurato): lo stadio Q111, simile al PARK della VW-NC03, non arriva al pin 7 e la sua funzione e' ignota.
