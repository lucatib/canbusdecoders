# Schemi e logica Ford: cosa esiste online

Ricerca del 2026-12-20. Auto: Ford Kuga Mk1 2010 (stessa base di Focus Mk2 e C-Max), bus a media velocità 125 kbit/s.

## Schemi
- Di Raise RZ-FD10 (o altre Raise Ford) non esiste uno schema pubblico: restano il nostro rilievo e le due schede simili in `../vw_nc03/` e `../volvo_od2/`.
- "Simplo": nessun risultato. Se è un nome sentito male, serve il nome esatto o una foto della scheda.
- Solo manuali di cablaggio dei venditori ([RZ-FD10/FD60](https://manuals.plus/ae/1005008844367882), [Gamnew](https://manuals.plus/ae/1005008859760320)): nessuno schema.

## Logica di decodifica (repository in `../riferimenti/`, ignorati da git)
- [fazerxlo/canbox-core](https://github.com/fazerxlo/canbox-core): scatoletta aperta per NUC131 (la nostra MCU), protocolli Raise (0x2E, 38400), Hiworld, Bagoo. Profili PSA e VAG, nessuno Ford. Dà la struttura da seguire per i pacchetti verso la radio.
- [icarome/VwRaiseCanbox](https://github.com/icarome/VwRaiseCanbox): protocollo Raise verso la radio; dice di poter usare una Ford facendo la decodifica CAN da sé.
- [roncapat/Ford-Fiesta-MK5-MS-CAN-bus](https://github.com/roncapat/Ford-Fiesta-MK5-MS-CAN-bus): unica fonte Ford MS-CAN trovata, 125 kbit/s.

| ID | Byte | Significato (Fiesta Mk5) |
| --- | --- | --- |
| 0x433 | 0 | porte: 0x80 anteriore sx, 0x40 anteriore dx, 0x08 bagagliaio |
| 0x433 | 3 | retromarcia 0x02 |
| 0x433 | 5 | chiusura centralizzata (valori nel README del repo) |
| 0x286 | 0 | 0x10 freno a mano, 0x80 anabbaglianti/posizione, 0x40 abbaglianti |
| 0x285 | 0 | chiave: `(b & 0x30) >> 4` = posizione 1, 2 o 3 |

Non verificato sulla Kuga Mk1: la Fiesta Mk5 è un'altra piattaforma. ACC resta senza mappatura finché non si cattura il bus. Gli ID Mustang (HS-CAN) in `parse_can_logs` non servono: bus diverso.

## Passo successivo sicuro
Catturare il bus MS-CAN della Kuga con la radio spenta e accesa, chiave in 3 posizioni, luci, retro, freno a mano, e confrontare con la tabella.

## Cavo
Il RZ-FD10 usa un cablaggio Ford a 16 poli sul lato auto. Il lato radio ATOTO S8 Lite (connettore a 8 poli del decoder) va identificato prima di comprare: non ho trovato un cavo con quel nome.

## Adattatori Ford Kuga Mk1 in vendita (AliExpress ed eBay)
Ricerca del 2026-12-20. Nessun firmware .bin trovato per RZ-FD10/FD60/FD69 né per altri modelli: non scaricati binari da fonti non verificate.
- [FDF2, CAN-UART nero 20+16 poli](https://www.aliexpress.com/item/1005002718903038.html), famiglia Raise probabile (manuale con logo Raise)
- [16 pin per Focus Mk2, Mondeo, Kuga](https://www.aliexpress.us/item/3256810474193187.html)
- [Kuga 2009-2012 con decoder CAN](https://www.ebay.com/itm/267118792135)
- Consiglio dei venditori: per aggiornamenti il firmware lo fornisce il venditore su richiesta dal numero di modello.
- Da fare: ritrovare nello storico ordini AliExpress dell'utente il venditore e il modello comprato.

### Dettagli dell'annuncio FDF2.20 (letto il 2026-12-20)
- Venditore: Upindo Official Store. Modello FDF2.20, CAN to UART, con PCB, 12 V, 75x45x18 mm, 39 g, connettori 20 poli + 16 poli, 25,49 EUR. Elenco Ford: Focus, Edge, Fiesta, Kuga, Everest, Mondeo, EcoSport, Tourneo, Transit, Taurus, Escape.
- Il link "Manuale utente" dell'annuncio e' morto (404): nessun pin-out ottenuto. Il manuale generico FDF2 sta su manuals.plus (pagina ASIN B0DXF6N221), protetta da controllo anti-bot.
- Annunci correlati: cablaggio 16 poli con decoder per Focus, Ecosport, Fiesta, C-Max, Escape (sigla FD-SS-05A); decoder Ford Transit/Kuga/Focus a 21 EUR.
- La FDF2 ha due connettori (20+16) come la nostra RZ-FD10: stessa famiglia probabile, ma non provato.

### Solo cavo (letto il 2026-12-20)
Cavi 16 poli per radio Android con alimentazione, senza scatoletta o con la scatoletta CAN. Non verificato quale serva alla Kuga Mk1 2010 con ATOTO S8 Lite.
- [Cavo 16 poli FD-SS-05A, 15,39 EUR, Shop1105900352](https://it.aliexpress.com/item/1005013498409365.html): per Focus, EcoSport, Fiesta, C-Max, Escape (Kuga non elencata).
- Correlati sulla stessa pagina: G-RZ-FD60 per Focus Mk3, 17,65 EUR; G-RZ-FD59, 19,99 EUR; cablaggio con decoder per Focus/Explorer/Edge/Kuga/Fiesta, 16,69 EUR.

## Ricerca allargata (2026-12-20, sera)
- **"Simplo" = probabilmente "Simple Soft"**: protocollo verso la radio con intestazione `AA 55`, 38400 baud; in [canbox-core](https://github.com/fazerxlo/canbox-core) e' indicato come "planned", senza codice. Altri protocolli nello stesso repo: Raise (0x2E), Hiworld, Bagoo. Non esistono schemi di scatolette Simple Soft.
- **Schemi**: gli unici pubblici restano smartgauges/canbox (VW-NC03 e Volvo OD2, in `../vw_nc03/` e `../volvo_od2/`) e il thread XDA ["CANBOX, CAN decoder reverse engineering"](https://xdaforums.com/t/canbox-can-decoder-reverse-engineering.4057759/) (pin-out a 20 poli e un KiCad di terzi, da leggere).
- **Mappatura CAN Focus Mk2/Mk2.5 (stessa base della Kuga Mk1)**: ["Ford Focus MK2 HS-CAN and MS-CAN Code Mapping"](https://forum.realdash.net/t/ford-focus-mk2-hs-can-and-ms-can-code-mapping/10063) (RealDash, Alvaro_Silva, marzo 2026, Focus 2.5 brasiliana 2012). Mappa luci, porte, bagagliaio, RPM, velocita'. File XML e catalogo PID su una cartella [Google Drive](https://drive.google.com/drive/folders/1vVO3ksMkpHyznsh1anvmr8c0--udSMEL) che richiede accesso (non scaricata) e non nel repository RealDash-extras. Priorita': ottenerli, e' la fonte piu' vicina alla Kuga.
- Altre fonti Ford: [guida Ford Owners Club](https://www.fordownersclub.com/forums/topic/31287-guide-for-focus-mk2mk25-c-maxkuga-~elm-327-cable-and-ff2-program/) per l'MS-CAN di Focus Mk2/C-Max/Kuga (ELM modificato).

### Thread XDA "CANBOX, CAN decoder reverse engineering" (6 pagine) e "CanBox versions" (13 pagine)
Letti il 2026-12-20: nessuno schema Ford, nessun KiCad di terzi trovato oltre a smartgauges. Utile:
- Trama Raise verso la radio: `2E cmd len dati chk`, con `chk = 0xFF - (cmd + len + dati) & 0xFF`. Esempio sterzo: `2E 26 02 hi lo chk`. Il decoder manda dati solo quando cambia qualcosa sul bus; la radio invia richieste.
- Baud: un utente dice che la Raise usa 9600 e le "SK" 38400; canbox-core dice 38400 per Raise. Da verificare con la radio ATOTO.
- Pin-out a 16 poli di una VW Raise: 1 GND, 9 B+, 2 CANH, 10 CANL, 11 ACC, 7 RX MCU, 16 TX MCU. Su una PA-SS-05 a 20 poli i pin "vuoti" sono programmabili: 3 ILL, 4 BRAKE, 12 REVERSE, 6+14 altoparlante, 7/16 key1/key2. Variano da modello a modello.
- Selezione protocollo sulla radio: nelle impostazioni di fabbrica si sceglie il tipo "Simple" o "Raise" e il modello auto. Simple e Raise sono protocolli diversi della stessa scatoletta lato radio.
- Consiglio per il cavo: confrontare pin per pin il connettore ISO della radio con quello del cavo del decoder; di solito vanno riordinati.
- Pagina con cablaggio di un altro decoder (KJD-SS-GM-05): https://dan.berladyn.online/gm/canbus-decoder-kjd-ss-gm-05-2018-08-16/
- Codice radio-scatoletta Android: https://github.com/runmousefly/Work/tree/master/mcuserial, https://github.com/cxsichen/helllo-world (canreader), https://github.com/morcibacsi/JunsunPSARemote

## Altri progetti GitHub simili (ricerca 2026-12-20)
Nessuno e' per Ford. Clonati in `riferimenti/` (ignorata) i primi cinque.
- [smartgauges/canbox](https://github.com/smartgauges/canbox): base di tutti; 45 fork controllati, profili nuovi solo Peugeot 407 (fazerxlo), Toyota Camry 40 (ax-iv), Mercedes W203 2005 (gus8313), Subaru SJ.
- [Dem0nis/canbox_subaru_sj](https://github.com/Dem0nis/canbox_subaru_sj): Subaru Forester SJ.
- [aerodomigue/esp32-canbox-nissan](https://github.com/aerodomigue/esp32-canbox-nissan): ESP32-C3, Nissan Juke, traduce i frame in protocollo RAV4 (esempio di scatoletta nuova con ESP32).
- [Futyka/Smart451-Waveshare-CANBOX](https://github.com/Futyka/Smart451-Waveshare-CANBOX): ESP32-S3, Smart 451.
- [pyaremenko/pajero-box](https://github.com/pyaremenko/pajero-box): Mitsubishi Pajero con Teyes CC3 (Hiworld patchato).
- [latonita/hiworld-custom-canbox](https://github.com/latonita/hiworld-custom-canbox): Hiworld, Jeep.
- [gus8313/canbox](https://github.com/gus8313/canbox): Mercedes W203 2005 (utile per la scatoletta Mercedes).

## Documento ufficiale del protocollo Raise (VW 1.4), trovato nel repo Nissan
In [aerodomigue/esp32-canbox-nissan](https://github.com/aerodomigue/esp32-canbox-nissan), `docs/protocols/raise-vw-polo/` (versione inglese .md, copia in `riferimenti/raise_protocollo/`). Chiude il dubbio sui baud.
- UART 5 V TTL, 8N1, **38400 baud fisso**. Trama `2E tipo lunghezza dati... chk`, `chk = (tipo + lunghezza + dati) XOR 0xFF`.
- ACK `0xFF`, NACK `0xF0` (un solo byte), entro 10 ms; ritrasmissione dopo 100 ms, stop dopo 3 tentativi.
- Decoder -> radio: 0x14 retroilluminazione, 0x16 velocita' (`(d1*256+d0)/16`), 0x20 tasti volante (d0 tasto, d1 stato), 0x21 clima, 0x22/0x23 radar, 0x24 info base (porte ecc., inviata a ogni cambio), 0x25 assistenza parcheggio, 0x26 angolo sterzo, 0x27 amplificatore, 0x30 versione, 0x41 carrozzeria.
- Radio -> decoder: 0x81 inizio/fine, 0x90 richiesta dati, 0xA0 amplificatore, 0xC0-0xC6 sorgente, tuner, media, volume, radar.
- Nello stesso repo: schema hardware ESP32 (`docs/images/hardware/schematic/SCHEMATIC.png`), PCB, guida `RADIO_SEND.md`. Il firmware fd10_radio.c oggi gestisce solo uscite ACC/ILL/PARK/REV, non queste trame verso la radio: e' il passo successivo se la radio ATOTO le richiede.

## Tasti del volante: come vengono gestiti
Due strade possibili; per la Kuga Mk1 2010 non si sa quale valga.
1. **Via CAN (comandi al volante sul bus).** Nella Fiesta Mk5 solo mode e seek mandano messaggi sull'MS-CAN, il volume no: ID `0x2D5`, byte 1, mode 0x10, seek su 0x40, seek giu' 0x80 ([repo Fiesta](https://github.com/roncapat/Ford-Fiesta-MK5-MS-CAN-bus)). Non verificato sulla Kuga.
2. **Via fili analogici KEY1/KEY2 (SWC1/SWC2).** Nella tabella della RZ-FD69 sono i pin 9 e 11 del 20 poli (ipotesi per la FD10); sulla Subaru OD-SBL-01 sono KEY1/KEY2 letti dall'MCU. Sono ingressi a scala di resistenze.
Verso la radio, in entrambi i casi, la scatoletta manda il pacchetto Raise `2E 20 02 tasto stato chk`: tasto 1 VOL+, 2 VOL-, 3 successivo, 4 precedente, 5 TEL, 6 MUTE, 7 SRC, 8 MIC; stato 0 rilasciato, 1 premuto, 2 pressione continua.
Da fare per capire la Kuga: catturare il bus premendo ogni tasto, e misurare i pin 9 e 11 con il tester mentre li si preme (se i tasti sono collegati ai fili della radio originale).
Nota: il firmware fd10_radio.c oggi non gestisce i tasti ne' invia pacchetti alla radio.

**Correzione (utente, 2026-12-20):** sulla sua installazione i tasti del volante vanno direttamente alla radio, che ha un suo decoder (ingressi KEY1/KEY2 della radio). La scatoletta CAN non deve gestirli: serve per le altre informazioni (ACC, luci, freno a mano, retromarcia, porte, ecc.). Le due strade sopra restano solo come riferimento.

**Correzione (utente, 2026-12-20):** i messaggi da usare sono quelli di Focus e Mondeo, non della Fiesta. Kuga Mk1, Focus Mk2 e Mondeo (Mk4 per l'epoca 2007-14, la Mk3 e' precedente: da verificare) condividono i protocolli. Il profilo del firmware e' tornato ai valori Focus Mk2 su `0x433` byte 3 (ILL 0x80, PARK 0x01, REV 0x02); la tabella Fiesta sopra resta solo riferimento. ACC e' un segnaposto da sostituire con una fonte Focus/Mondeo (per esempio la mappatura RealDash della Focus Mk2.5).

**Nota (utente, 2026-12-20):** la sua auto ha il pulsante di avviamento, non la chiave (come la Mondeo). La posizione chiave della Fiesta (`0x285`) quindi probabilmente non vale: ACC va ricavato dallo stato di accensione del pulsante, da catturare sul bus (premendo il pulsante senza freno = ACC, poi con freno = motore).

## Mondeo: progetti e profili trovati (2026-12-20)
- Nessun progetto pubblico con gli ID CAN di accensione/luci/retromarcia della Mondeo trovato.
- Profilo Raise per Mondeo nell'APK TEYES: `CAR_RZC_07_12Mengdiou` (Mondeo 2007-2012, epoca Mk4) e `CAR_RZC_13_20Mengdiou`: dice che esiste una famiglia Raise RZC Ford che copre Mondeo e Focus; il suo protocollo seriale e' nella scatoletta, non nell'APK.
- [schoolpost/ford-gps-module](https://github.com/schoolpost/ford-gps-module): modulo sull'MS-CAN a 125 kbit/s; nota che i moduli vanno in sleep senza traffico CAN. Rilevante per il problema del bus ad auto chiusa.
- [commaai/opendbc](https://github.com/commaai/opendbc), file `ford_cgea1_2_ptcan_2011.dbc`: DBC Ford, ma del PT-CAN (HS-CAN), non dell'MS-CAN a 125 kbit/s su cui lavora la scatoletta.
- [pyrocrazy130/ford-can-bus](https://github.com/pyrocrazy130/ford-can-bus): registrazioni candump di una Ford, utili solo come esempio di cattura.
- Se l'utente ricorda il nome del progetto sulla Mondeo, aggiungerlo qui.

**Conferma dell'utente (2026-12-20):** pulsante di avviamento senza freno = accessori; con il freno premuto = accensione/avviamento. ACC della scatoletta deve restare attivo in entrambi gli stati. Cattura da fare: pulsante senza freno (accessori), con freno (accensione), spento; cercare il messaggio che distingue i tre stati.
