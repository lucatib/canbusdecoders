# Raise RZ-FD10: dalle foto allo schema e al layout

Procedura completa, dall'inizio alla fine, usata per ricostruire in KiCad la scheda `FD_NE(L)05` della scatoletta CAN bus Raise RZ-FD10. Per ogni passaggio: cosa è stato fatto, perché, cosa ne è uscito e cosa è andato storto.

> **Quanto fidarsi.** Il circuito è una ricostruzione. Sono misurate col tester solo le connessioni di CAN, SWD, reset e poche altre. La maggior parte viene dalle foto, dal confronto con schede simili o da una scelta ragionata. Le piste del layout sono dell'autorouter, **non** quelle originali. La scheda non va prodotta così com'è.

[Torna al README principale](../../README.md)

## Il percorso in breve

| Passo | Ingresso | Risultato |
| --- | --- | --- |
| [1. Foto](#1-foto) | scheda smontata | due foto 4K, fronte e retro, più una a luce radente |
| [2. Chip e datasheet](#2-chip-e-datasheet) | sigle lette | piedinature note |
| [3. Misure col tester](#3-misure-col-tester) | punti dubbi | connessioni certe |
| [4. Foto in millimetri](#4-foto-raddrizzate-in-millimetri) | foto 4K | immagini in scala, con i due lati allineati |
| [5. Filtri](#5-filtri-per-vedere-le-piste) | immagini in scala | piste leggibili |
| [6. Censimento](#6-censimento-dei-componenti) | immagini | 263 posizioni: 174 montate, 89 vuote |
| [7. Parti vitali](#7-prima-le-parti-vitali) | datasheet e foto | SWD, alimentazioni, reset, clock |
| [8. Reti](#8-le-altre-reti) | stadi ripetuti, schemi simili | modello con livelli di certezza |
| [9. Eliminazione](#9-forza-bruta-a-eliminazione) | 155 scelte aperte | zero scelte aperte |
| [10. Schema](#10-schema) | modello | schema KiCad |
| [11. Layout](#11-layout) | schema e posizioni | scheda KiCad |
| [12. Controlli](#12-controlli) | schema e layout | DRC, ERC, confronto con le foto |
| [13. MCP](#13-metodo-da-portare-nellmcp) | tutto quanto sopra | cosa automatizzare |

## 1. Foto

![Foto di partenza](immagini/01_foto.jpg)

Le foto arrivano da un telefono che trasmette in 4K al PC. Lo script [cattura_nitidi.py](../strumenti/cattura_nitidi.py) legge il flusso e tiene il fotogramma più nitido di ogni finestra.

- **Perché un flusso e non uno scatto:** si muove il telefono e si sceglie dopo. La nitidezza si misura solo al centro, dove si inquadra, così lo sfondo non conta.
- **Luce frontale** per le piste. **Luce radente** per le sigle: uno dei due SOP-8 sembrava senza marcatura, di lato si legge `4558D`.
- **Commento:** pochi riflessi e scheda quasi parallela all'obiettivo contano più della risoluzione. Il cicalino copre alcune piste e una resistenza: quella zona resta cieca.

Originali: [fronte](../foto/raise_fd10_fronte_4k.jpg), [retro](../foto/raise_fd10_retro_4k.jpg), [luce radente](../foto/raise_fd10_sop8_luce_radente_4k.jpg), [etichetta](../foto/raise_fd10_etichetta_involucro.jpg).

## 2. Chip e datasheet

| Sigla | Componente | A cosa serve qui |
| --- | --- | --- |
| `Pocket Link B11 2056AFA` | micro LQFP48 compatibile con Nuvoton NUC131 | logica, CAN, seriale |
| `SIT1044T` | transceiver CAN | bus dell'auto |
| `W4052` | TPW4052, doppio multiplexer 4:1 | selezione audio |
| `4558D` (due) | doppio operazionale | audio |
| `3201-50` | regolatore 5 V | micro e CAN |
| `78M08` | regolatore 8 V | parte analogica |

**Ragionamento.** I due 4558D potevano sembrare transceiver CAN, perché hanno lo stesso contenitore a 8 piedini. La sigla ha chiuso il dubbio. Il micro è rimarcato: la compatibilità con il NUC131 viene dai cinque fori SWD, che combaciano tutti con quella piedinatura. Il modello esatto resta da leggere via SWD.

Dettagli: [raise_hardware.md](../raise_hardware.md).

## 3. Misure col tester

Poche misure, scelte dove una risposta ne chiarisce molte.

| Misura | Cosa conferma |
| --- | --- |
| Fori 1-5 verso micro 11, 29, 31, 30, 46 | header SWD: VDD, SWDIO, massa, SWCLK, reset |
| Micro 17 e 18 verso SIT1044T 4 e 1 | ricezione e trasmissione CAN |
| Micro 21 verso SIT1044T 8 | standby del CAN comandato dal firmware |
| Connettore 3 e 4 verso SIT1044T 7 e 6 | CANH e CANL |
| Foro 1 verso SIT1044T 3 | 5 V comune a micro e CAN |

Anche un "non suona" è utile: il contatto 16 del connettore non arriva a nessun piedino del micro. Quindi la seriale verso la radio passa da transistor, e la continuità non basta a trovarla.

![Zone segnate per le misure](immagini/04_note.jpg)

Registro: [raise_continuita.md](../raise_continuita.md).

## 4. Foto raddrizzate in millimetri

![Foto raddrizzate](immagini/02_raddrizzate.jpg)

Con `prepare_board_photos` si danno i quattro angoli della scheda (39,4 x 66,0 mm) e si ottengono immagini senza prospettiva, in scala. La scala è controllata sul passo dei connettori, 2,0 mm.

I due lati si allineano sui fori passanti. Da retro a fronte: `x = 39,42 - x_retro`, `y = y_retro + 0,13`.

**Commento.** È il passaggio che regge tutti gli altri: con i millimetri, un via sul fronte si ritrova sul retro e ogni piazzola ha una coordinata riusabile in KiCad. I pezzi alti (cicalino, elettrolitico, connettori) appaiono spostati per prospettiva: per loro si leggono le piazzole, non il corpo.

Immagini: [front.png](../foto/preparate/front.png), [back.png](../foto/preparate/back.png), [retro visto dal fronte](../foto/preparate/back-through-front.png), [dati di scala](../foto/preparate/board_photos.json).

## 5. Filtri per vedere le piste

La stessa zona attorno al micro con i quattro filtri di `view_board_photo`. La griglia è di 1 mm.

![Filtri contrast e relief](immagini/03_filtri_a.jpg)
![Filtri gaps e colour](immagini/03_filtri_b.jpg)

| Filtro | Quando usarlo |
| --- | --- |
| `contrast` | prima occhiata, sigle, polarità |
| `relief` | il migliore per seguire piste vicino a serigrafia e riflessi |
| `gaps` | mostra i solchi fra le piste: utile nei fasci paralleli, inutile sopra i componenti |
| `colour` | distingue isole di rame e piste con poco contrasto |

**Metodo.** Leggere il percorso a occhio, scrivere i punti in millimetri, farli controllare a `propose_connections_from_photo`, che verifica se sotto c'è rame continuo. Otto percorsi hanno superato il controllo.

![Percorsi di REV e ACC seguiti fra i due lati](immagini/05_percorsi.jpg)

**Cosa non ha funzionato**
- Inseguimento automatico: 195 connessioni, molte fra i due capi della stessa resistenza. Scartate tutte.
- Forza bruta sull'immagine (il percorso migliore fra ogni coppia di piazzole vicine, tre passate): AUC 0,33-0,35, dove 0,5 è il caso. Non distingue il vero dal falso.

**Lezione:** su questa scheda il filtro aiuta l'occhio, non lo sostituisce. L'automatismo è buono per verificare un percorso proposto, non per inventarlo.

## 6. Censimento dei componenti

![Retro con molte sedi vuote](immagini/06_retro_relief.jpg)

Ogni posizione ha sigla, valore letto, contenitore, lato, coordinate e stato.

- **Montati:** 174.
- **Sedi vuote:** 89, compreso l'header SWD. Si riconoscono da due piazzole lucide con verde in mezzo. Fanno pensare a una scheda comune a più varianti.
- **Nascosti:** R103 è sotto il cicalino. È dedotta: lo stesso stadio è ripetuto tre volte e nel terzo manca solo lei.
- **Doppioni:** cinque nomi del vecchio censimento indicavano pezzi già contati, trovati confrontando le coordinate.

**Ragionamento.** Sapere cosa *manca* restringe il problema quanto sapere cosa c'è: le piste che finiscono in una sede vuota si possono ignorare.

## 7. Prima le parti vitali

Per ogni piedino obbligatorio del micro il datasheet dice quale componente *deve* esserci. Si parte dal piedino e si cerca il pezzo, non il contrario.

| Parte | Risultato | Certezza |
| --- | --- | --- |
| SWD | cinque fori accanto al micro | tester |
| Alimentazione | 12 V, diodo, 100 µF, 5,1 Ω, regolatore 5 V | foto |
| 8 V | 78M08 acceso da un transistor (Q116) | pista seguita dal transistor al regolatore, comando ipotizzato |
| Condensatore dell'LDO interno | C109 sul piedino 10 | pista seguita |
| Reset | R175 da 47k verso 5 V, C120 verso massa | piedino misurato, pezzi visti in foto |
| Quarzo | nessuno trovato, nemmeno una sede vuota | foto |

**Commenti**
- C109 era stato scambiato per un filtro d'ingresso. È bastato chiedersi dove fosse il condensatore che il datasheet pretende.
- Senza quarzo il micro usa quasi certamente l'oscillatore interno. Per il CAN la sua precisione va verificata.
- Polarità dell'elettrolitico: il settore nero indica il meno, gli angoli smussati della serigrafia il più. La prima lettura era invertita: ora si pretende che i due indizi concordino.

## 8. Le altre reti

Quattro appoggi, in ordine di forza:

1. **Stadi ripetuti.** Le uscite REV, ILL e ACC sono tre copie dello stesso circuito. Risolta una, le altre seguono.
2. **Scheda sorella.** Esiste lo schema, ricavato da terzi, di una Raise per Volkswagen con lo stesso micro. Coincide in tutti i piedini misurati, quindi serve da guida per seriale e uscite. Vedi il [confronto](../schemi_simili/confronto.md).
3. **Valori tipici.** 47k e 10k attorno a una base, 22k e 10k su un gate, due da 68 Ω come terminazione CAN divisa, 10k e 22k in un amplificatore differenziale.
4. **Vicinanza**, solo in mancanza d'altro.

Ogni connessione porta la sua certezza: misurata, pista controllata, vista, ipotesi. **I livelli non si mescolano mai:** una foto non può confermare quello che spetta al tester. Nello schema le reti con almeno un'ipotesi hanno un `?` in fondo al nome.

## 9. Forza bruta a eliminazione

La forza bruta sull'immagine aveva fallito. L'idea che ha funzionato è diversa: bloccare a ogni passata ciò che è diventato certo e provare le combinazioni solo sul resto, con sempre meno gradi di libertà.

I gradi di libertà sono tre: quale fra più pezzi uguali fa un certo mestiere, in che verso è montato, quale piedino del micro comanda cosa.

| Passata | Cosa si blocca | Scelte aperte | Bit |
| --- | --- | --- | --- |
| 0 | partenza, solo pezzi montati | 155 | 560 |
| 1 | tester e piste seguite | 149 | 529 |
| 2 | piedini vitali: LDO, reset, 5 V, massa | 144 | 504 |
| 3 | alimentazioni, CAN, multiplexer | 129 | 445 |
| 4 | stadi REV, ILL, ACC e scheda sorella | 104 | 336 |
| 5 | ingressi analogici, solo su piedini ADC | 99 | 313 |
| 6 | scambi con margine di almeno 6 mm | 98 | 308 |
| 7 | scambi con margine di almeno 3 mm | 96 | 300 |
| 8 | scambi con margine di almeno 1 mm | 51 | 133 |
| 9 | scelta finale, a indovinare | 0 | 0 |

Nelle passate 6-8 si provano tutti gli scambi e le inversioni fra pezzi uguali e si tiene la soluzione con meno rame. Il margine è quanto peggiora la migliore alternativa: se è grande, il pezzo si blocca.

**Commenti**
- **Zero scelte aperte non vuol dire verificato.** Vuol dire che per ogni pezzo è stata fatta una scelta sola. Le ultime 51 sono indovinate.
- **L'indizio visto batte il criterio automatico.** In un primo giro il rame corto aveva spostato R169, che le note davano accanto alla pista del piedino 33. Ora è bloccata prima degli scambi.
- **Limite.** Il metodo scambia pezzi dentro il circuito ipotizzato. Se uno stadio è sbagliato in partenza, non se ne accorge.
- **Verifica debole.** Per 21 pezzi su 24 già ritenuti sicuri la posizione attuale è anche la più corta. Alcuni però erano stati riconosciuti proprio dalla vicinanza.

Codice: [risolvi.py](../kicad/modello/risolvi.py). Esito pezzo per pezzo, con l'alternativa migliore: [passate.json](../kicad/modello/passate.json).

## 10. Schema

![Schema KiCad generato](immagini/07_schema.png)

Generato dal modello con `generate_schematic_from_model`: 174 componenti divisi per funzione, collegati con etichette di rete. In arancione tutto ciò che è da verificare. I piedini senza connessione nota sono segnati come non usati, ma i piedini 45 e 47 del micro hanno una pista visibile: non sono davvero liberi.

[Schema in PDF](../kicad/modello/collegata/raise_fd10_schema.pdf) · [file KiCad](../kicad/modello/collegata/raise_fd10_foto.kicad_sch) · [mappa dei piedini del micro](../mappa_mcu.md)

## 11. Layout

![Layout KiCad, rosso fronte e blu retro](immagini/08_layout.png)

1. `generate_board_from_model` mette ogni impronta dove la foto mostra il pezzo.
2. [allinea_rotazioni.py](../kicad/modello/allinea_rotazioni.py) confronta le piazzole con il modello. Al primo giro 42 pezzi risultavano ruotati, quasi tutti sul retro, con le reti sul capo sbagliato.
3. [regole.py](../kicad/modello/regole.py) imposta piste da 0,15 mm e distanze da 0,13 mm.
4. Freerouting completa le piste: nessuna connessione aperta.

**Commento.** Le posizioni sono quelle vere, le piste no. I percorsi letti in foto oggi si salvano come connessioni, non come tracciati, quindi KiCad non può ridisegnarli. Mancano anche i quattro fori di fissaggio.

[Layout in PDF](../kicad/modello/collegata/raise_fd10_layout.pdf) · [file KiCad](../kicad/modello/collegata/raise_fd10_foto.kicad_pcb)

## 12. Controlli

![Confronto fra foto e KiCad](immagini/09_confronto.jpg)

| Controllo | Esito |
| --- | --- |
| Netlist dello schema contro il modello | 129 reti su 129 |
| Connessioni aperte | 0 |
| Cortocircuiti | 0 |
| DRC | 2 errori: due tratti larghi 0,09 mm |
| ERC | 0 errori, 2 avvisi su SWDIO e SWCLK, perché l'header non è montato |

Gli avvisi su ingombri e scritte sovrapposte sono disattivati: la scheda vera è più fitta delle impronte standard. Restano 174 avvisi sui campi descrittivi delle impronte, senza effetto elettrico.

**Commento.** Questi controlli dicono che schema e layout sono coerenti fra loro, **non** che corrispondono alla scheda vera. Quello lo dice solo il tester.

## 13. Metodo da portare nell'MCP

Niente di questo è ancora implementato. L'elenco completo è in [strategie_mcp.md](../strategie_mcp.md).

1. **Partire dai piedini vitali**: dato il micro, elencare cosa cercare attorno a ogni piedino e segnalare ciò che manca.
2. **Eliminazione a passate**: accettare blocchi certi, contare le scelte residue, proporre la misura che ne toglie di più e ricalcolare dopo ogni lettura.
3. **Sedi vuote** riconosciute prima di generare, ed escluse da schema, scheda e DRC.
4. **Piste vere**: salvare i punti dei percorsi confermati e disegnarli.
5. **Lato posteriore**: specchiare bene impronte e numerazione.
6. **Controllo delle rotazioni** automatico dopo la generazione.
7. **Mai unire** i due capi dello stesso componente durante l'inseguimento.
8. **Certezza sempre visibile**, dal modello allo schema.

## Rifare tutto

Con le foto preparate e il modello [raise_fd10.json](../kicad/modello/raise_fd10.json), dalla cartella `raise/kicad/modello`:

1. `python risolvi.py` scrive `raise_fd10_finale.json` e `passate.json`.
2. Nell'MCP KiCad: `generate_schematic_from_model` e `generate_board_from_model`, in una cartella `collegata` vuota.
3. `python regole.py`, poi `route_board` con Freerouting, poi ancora `python regole.py`, perché il salvataggio riscrive le regole minime.
4. `mark_pins_unused` sui piedini liberi, poi `run_drc` e `run_erc`.

Quando arriva una misura nuova si aggiunge al modello come `continuity` e si riparte dal punto 1.
