# Raise RZ-FD10: cosa risulta sull'hardware (ricerca del 2026-12-20)

**Esito:** nessuno smontaggio, foto della scheda, schema o documento FCC trovato per RZ-FD10, RZ-FD09/11 o RZ-FD60. Il microcontrollore e il transceiver CAN restano sconosciuti finché non si legge la scheda.

Trovato solo:
- Schede prodotto e manuali (manuals.plus, Amazon, eBay): RZ-10 / RZ-FD10 / RZ-FD60, marchio Raise (RZC), 16 pin, alimentazione 12 V (9-16 V), per Ford Focus 2011-2019, Fiesta, Edge, Explorer, con Sync. Un annuncio lo dice non adatto al Focus 2014-2019 restyle.
- La scatoletta si configura dalla radio (menu servizio, impostazioni CAN, scelta "RAISE RZC" e modello), non sulla scatoletta. L'etichetta riporta modello e versioni software e hardware.
- Il progetto GitHub icarome/VwRaiseCanbox riguarda la radio (MTK 8227L), non la scatoletta. Dà il formato Raise-VW: UART 38400 8N1, trama `2E ID LEN DATI CHECK`, con CHECK = 0xFF meno la somma dei byte esclusa l'intestazione. Il profilo Ford potrebbe essere simile, non verificato.

Per identificare i chip: foto nitida di entrambe le facce della scheda, in particolare le sigle del chip principale e del transceiver CAN, più l'etichetta con le versioni.

## Scheda Raise dell'utente (foto e macro del 2026-12-20)
Serigrafia: `睿志诚 Raise`, `FD_NE(L)05`, `2020.12.24` (data del layout). Lato saldature: `UL E327899 94V-0 ZKD-2`, codice data `22 16`.

Componenti, con le marcature lette dalle foto macro:
- **Transceiver CAN:** SOP-8 in alto a destra, vicino al connettore a 10 pin. Marcatura `SIT1044T` (parte della sigla è poco contrastata, ma `1044` si legge in più foto). È un transceiver CAN ad alta velocità a 5 V con modalità standby (pin STB), della classe del TJA1044T. Fonte: [datasheet SIT1044](https://mt-system.ru/upload/SIT1044-datasheet.V1.5-en.pdf). Non ho confermato la piedinatura identica al TJA1044T: va controllata sul datasheet.
- **Secondo transceiver: aperto.** L'utente indica due transceiver nella vista dall'alto, uno a sinistra e uno a destra. I due SOP-8 ai lati dell'header a 5 fori portano entrambi `4558D JRC ZY2150` (quello di destra si legge solo con luce radente), che corrisponde a un doppio operazionale (per esempio UMW JRC4558D, SOP-8, [scheda LCSC](https://www.lcsc.com/product-detail/C443686.html)), non a un transceiver CAN. Resta da stabilire a quali pin e a quali linee del connettore sono collegati.
- **MCU:** QFP-48, marcatura `Pocket Link`, `B11 2056AFA` (la lettura precedente `3U50AFA` era sbagliata), lotto `2146B1022`, `CHN`, logo ARM. Marcatura riconfermata su foto 4K nitida: `foto/raise_fd10_fronte_4k.jpg` (fronte intero, silkscreen `Raise FD_NE(L)05 2020.12.24`). Probabile Nuvoton NUC131 o simile rimarcato (vedi sotto). Flash e protezione di lettura sconosciute.
- **Multiplexer analogico:** TSSOP-16 con logo 3PEAK, `W4052 BDLc`. Confermato come 3PEAK TPW4052 (doppio 4:1, 12 V): il datasheet indica `W4052` come marcatura del TSSOP16.
- **Due SOP-8 ai lati dell'header, vicino al connettore a 8 pin** (molte resistenze da 4,7 kOhm intorno). Su foto 4K del 2026-12-20: quello a sinistra porta `4558D JRC ZY2150` (letto bene, ruotato di 90 gradi). Quello a destra con luce frontale sembra senza marcatura, ma con luce radente si legge la stessa scritta (`4558D`, `JRC`, `ZY2150`, meno nitida: `foto/raise_fd10_sop8_luce_radente_4k.jpg`). Quindi entrambi sono probabilmente il doppio operazionale JRC4558D. Funzione non nota.
- **Regolatori:** sul retro, in TO-252, `78M08` (letto bene su foto 4K, con logo e codice `FYAI`): è un regolatore lineare da 8 V, quindi la scheda ha una rete a 8 V e non solo a 5 V. Più un LDO piccolo marcato `3201-50` (probabile uscita 5,0 V, non verificato). Da capire: da quale ingresso partono, e se 5 V alimenta MCU e SIT1044T.
- **Etichetta dell'involucro** (`foto/raise_fd10_etichetta_involucro.jpg`, letta il 2026-12-20): `睿志诚-协议车系 (支持360全景)`, `P/N: RZ-FD10`, `SW: V0027`, `HW: FD-NEL-0009`, `适用范围: 福特全系豪华版` (Ford, tutta la gamma, versione "lusso", traduzione mia dal cinese), data `(22.09.12)`. Conferma che la scheda è una RZ-FD10; si noti che il firmware (22.09.12) è successivo alla data sul PCB (2020.12.24). Il QR code porta a un indirizzo WeChat (`weixin.qq.com/r/...`), non aperto.
- **Retro** (`foto/raise_fd10_retro_4k.jpg`): connettori a foro passante, file di pad 2x10 in alto e 2x8 in basso; il pad quadrato del pin 1 dell'header a 5 fori è a destra visto dal retro. A sinistra c'è un footprint a 8 pin **non montato** (con tacca del pin 1) circondato da molte piazzole 0603 vuote, e una piazzola rettangolare con 8 fori di funzione non nota. Silkscreen: `94V-0 E327899 ZKD-2`, `22 16`.
- **Transistor** SOT-23 marcati `1AM` (di solito NPN tipo 3904), diodo `M7`, diodo `JG`, zener di vetro rosso, condensatore 100 uF 16 V, cicalino.
- **Header a 5 fori non montato**, accanto all'MCU: SWD, vedi `raise_continuita.md`.
- **Connettori:** dalle foto frontali risultano a due file: 2x10 (20 pin) in alto e 2x8 (16 pin) in basso, passo 2,0 mm. Coincide con un manuale che cita interfacce a 16 e 20 pin. Quale va alla radio e quale all'auto non è verificato.
- **Vicino ai pin CAN del SIT1044T** ci sono due resistenze marcate `680` (68 Ohm). Dalle foto: CANH (pin 7) e CANL (pin 6) vanno diretti al connettore a 20 pin; ogni resistenza parte da una delle due linee e l'altro capo passa sotto il SIT1044T, quindi probabile terminazione divisa 68+68 Ohm. Prova: circa 136 Ohm tra pin 6 e 7 a scheda spenta. Sul connettore: CANH = pin 3, CANL = pin 4 (confermati col tester).

## Ipotesi sul blocco del bus (da verificare, non provate)
Un transceiver con standby tiene il bus occupato solo se resta in modo normale e trasmette, oppure se il suo TXD resta basso (dominante). Misure da fare a scatoletta collegata all'auto chiusa, con oscilloscopio o analizzatore logico: livello su STB e su TXD del SIT1044T, tensione tra CANH e CANL, presenza di trame emesse dalla scatoletta. Prima prova su banco con alimentazione 12 V e senza bus collegato, per leggere i livelli a riposo.

Da fare: verificare con il tester se i pin 6 e 7 (CANL, CANH) dei due SOP-8 ai lati dell'header arrivano ai pin CAN del connettore; pin dei due connettori; continuità e tensioni sull'header a 5 fori; confronto con il datasheet SIT1044 per i pin 1-8.

## Piedinatura dai datasheet (SOP-8, vista dall'alto, pin 1 vicino al puntino, numerazione antioraria)
Datasheet scaricati in `../datasheet/sit1044/` ([SIT1044 V1.5](https://mt-system.ru/upload/SIT1044-datasheet.V1.5-en.pdf)) e `../datasheet/jrc4558d/` (UMW JRC4558D). Il PDF del JRC4558D su LCSC era una pagina HTML, quindi ho usato la copia su szlcsc.

**SIT1044T** (pin 5 non collegato nella versione T; con VIO solo nelle versioni /3):
| Pin | Segnale | Funzione |
| --- | --- | --- |
| 1 | TXD | ingresso dati da trasmettere (dall'MCU) |
| 2 | GND | massa |
| 3 | VCC | alimentazione 5 V |
| 4 | RXD | uscita dati ricevuti (verso l'MCU) |
| 5 | N.C. | non collegato |
| 6 | CANL | bus CAN, linea bassa |
| 7 | CANH | bus CAN, linea alta |
| 8 | STB | controllo standby |

Il datasheet include un timeout di TXD dominante (circa 3 ms tipico): se TXD resta basso più di quel tempo il transceiver rilascia il bus. Le specifiche del trasmettitore sono date con STB = 0 V, quindi STB basso è la modalità normale; non ho trovato nel testo estratto una tabella delle modalità, per cui "STB alto = standby" è dedotto e va confermato sul datasheet.

**JRC4558D** (doppio operazionale, marcatura `4558D` confermata nel datasheet UMW):
| Pin | Segnale | Pin | Segnale |
| --- | --- | --- | --- |
| 1 | OUT1 | 5 | IN2+ |
| 2 | IN1- | 6 | IN2- |
| 3 | IN1+ | 7 | OUT2 |
| 4 | VEE (negativa, a massa se alimentato singolo) | 8 | VCC |

Quindi sui pin 6 e 7 di un 4558D ci sono IN2- e OUT2, non CANL e CANH. Se invece sono transceiver, i pin 6 e 7 sono CANL e CANH. È il discriminante per la prova di continuità.



**TPW4052** (TSSOP-16, vista dall'alto, datasheet in `../datasheet/tpw4052/`, marcatura `W4052` confermata): doppio multiplexer analogico 4:1.
| Pin | Segnale | Pin | Segnale |
| --- | --- | --- | --- |
| 1 | B0 | 9 | S1 |
| 2 | B2 | 10 | S0 |
| 3 | B (comune) | 11 | A3 |
| 4 | B3 | 12 | A0 |
| 5 | B1 | 13 | A (comune) |
| 6 | /E (abilitazione, attivo basso) | 14 | A1 |
| 7 | VEE | 15 | A2 |
| 8 | GND | 16 | VCC |

Due ingressi di selezione, S0 e S1, scelgono il canale su entrambe le sezioni. Serve alla radio per scegliere quali segnali analogici arrivano all'MCU o al connettore; quali segnali sono, non è noto.

## MCU "Pocket Link"
Piedinatura compatibile con Nuvoton NUC131 / NUC130 / NUC140 LQFP48 (Cortex-M0 con CAN): tutti e 5 i fori dell'header SWD coincidono, vedi `raise_continuita.md`. Non è compatibile pin a pin con STM32F1/GD32F1. Modello esatto da confermare leggendo l'ID via SWD.

## Manuali trovati (2026-12-20)
Pagine rivendita su manuals.plus, riassunti generici del venditore, non documenti Raise ufficiali; il sito blocca le letture automatiche (403), si leggono solo da browser. Nessuna descrive il protocollo seriale né i pin dei connettori a 20 e 16 pin della scatola.
- [FORD-RZ-10 / RZ-FD10 / RZ-FD60](https://manuals.plus/ae/1005008844367882): kit con cablaggio a 16 pin; la scatola si innesta in un connettore dedicato del cablaggio principale. Compatibilità dichiarata incoerente tra le fonti (Focus 2011-2019, Fiesta, Edge, Explorer oppure C-Max, Custom, EcoSport, Kuga, Mondeo, Ranger, Transit). Nessuna tabella dei pin.
- [FORD-RZ-09](https://manuals.plus/ae/1005006745863530): tabella dei 16 pin del cablaggio lato radio, non della scatola: A1 GND, A2 BATT 12 V, A3 non usato, A4 ILL, A5 retromarcia, A6 KEY2, A7 KEY1, A8 ANT, A9-A16 altoparlanti. Configurazione dalla radio: marca "Raise (RZC)" e modello. Citate come radio compatibili le piattaforme Topway, xyauto, nowada, ftytek (FYT).

## Piedinatura di una scatola Raise con gli stessi connettori (RZ-FD69, non la nostra)
Fonte: [pagina del rivenditore Pinmany RZ-FD69](https://manuals.plus/ae/1005010415809657), costruttore dichiarato RAISE; testo del venditore, l'immagine originale non è stata controllata. Scatola con connettori da 16 e 20 pin, passo 2,0 mm, 12 V (9-16 V), per radio con connettore a 8 pin e seriale TX/RX. **È un altro modello: per la RZ-FD10 questa tabella è solo un'ipotesi da verificare con il tester.**

Connettore a 20 pin: 1 GND, 2 BATT +12 V, 3 CAN-H, 4 CAN-L, 5 NC, 6 ACC-OUT, 7 BRAKE-OUT, 8 REV-OUT, 9 SWC1, 10 ILL-OUT, 11 SWC2, 12 NC, 13 UART-RX, 14 NC, 15 NC/AD1, 16 UART-TX, 17 NC, 18 NC, 19 NC/AD2, 20 NC/ACC-IN.

Connettore a 16 pin (solo audio): 1 Stereo RIN-, 2 Stereo RIN+, 3 Stereo LIN-, 4 Stereo LIN+, 5 MONO+, 8 MONO-, 10 AUX LOUT, 11 AUX GND, 12 AUX ROUT; gli altri NC.

Cosa ne segue (ipotesi, da verificare sulla RZ-FD10):
- Sul 20 pin ci sono sia il CAN dell'auto (pin 3 e 4) sia la seriale verso la radio (pin 13 e 16), insieme a BATT, GND, ACC, freno, retromarcia, illuminazione e tasti del volante. Il 16 pin sarebbe solo audio, quindi la separazione non è "auto contro radio" come avevo ipotizzato.
- I due operazionali 4558D (audio) e il multiplexer W4052 potrebbero servire al percorso audio del 16 pin (ingressi stereo e mono, uscita AUX), non al CAN. Il cicalino è coerente con segnali acustici.
- La scatola è alimentata da BATT (12 V fisso): resta alimentata a auto chiusa, e ACC-OUT è un'uscita generata dalla scatola, non un ingresso.

Controllo sull'immagine originale della piedinatura RZ-FD69 (2026-12-20): il testo della pagina aveva due pin 20-pin scambiati; correggo qui. Giusto è: 14 NC, 15 NC/AD1 (nell'elenco sopra già corretto). Il disegno mostra entrambi i connettori con pin 1 in basso a sinistra e pin 2 in basso a destra: i pin dispari sono nella colonna sinistra, i pari in quella destra, e i numeri crescono verso l'alto (15/16 e 19/20 in cima). Immagine del rivenditore, vale per la RZ-FD69, non verificata sulla RZ-FD10.

## Schemi di scatolette simili
Trovato lo schema di una Raise con lo stesso MCU "Pocket Link" (VW-RZ-08, scheda VW_NC03): confronto pin per pin e misure da fare in `similar_schematics.md`.
