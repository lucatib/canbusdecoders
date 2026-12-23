# Strategie per decodificare una scheda dalle foto, da portare nell'MCP KiCad

Raccolte sulla RZ-FD10 (263 sedi, 2 strati, due foto 4K). Non ancora implementate.

## Ordine di lavoro che rende
1. **Programmazione**: header SWD/JTAG, dai fori vuoti vicino all'MCU.
2. **Alimentazioni**: connettore, diodo di protezione, condensatore di bulk, regolatori, condensatori di uscita.
3. **Piedini vitali dell'MCU dal datasheet**: VDD, VSS, AVDD, condensatore dell'LDO interno, reset (resistenza verso VDD + condensatore verso massa), quarzo.
4. **Bus** (CAN) e uscite di potenza.
5. Ingressi, seriale, audio: per ultimi, perche' sono i piu' ipotetici.

Per ogni piedino vitale il datasheet dice quale componente *deve* esserci: si parte dal piedino e si cerca il pezzo, non il contrario. Cosi' e' uscito C109 = condensatore di LDO_CAP (piedino 10), prima scambiato per un filtro.

**Quarzo o risonatore**: seguire i due piedini XT1. Se le piste proseguono affiancate senza un componente a 2-3 piazzole e due condensatori verso massa, il quarzo non c'e' e l'MCU usa l'oscillatore interno.

## Cosa ha funzionato
- Scala dal passo del connettore, fori di fissaggio come riferimenti per allineare i due lati.
- `relief` per vedere le piste anche accanto a serigrafia e riflessi; `gaps` per separare fasci paralleli; `colour` per le isole di rame.
- Leggere il percorso a occhio con la griglia in mm, poi farlo controllare a `propose_connections_from_photo`: 8 percorsi confermati.
- Stadi ripetuti uguali (REV, ILL, ACC): risolto uno, gli altri seguono, compreso il pezzo coperto dal cicalino (R103).
- Valori tipici: 47k base-emettitore + 10k di base; 22k + 10k sul gate; 68+68 ohm di terminazione CAN divisa; 10k/22k negli stadi differenziali.
- Polarita' degli elettrolitici: settore nero = meno, angoli smussati della serigrafia = piu'. I due indizi devono concordare.
- Tre livelli di certezza sempre distinti: tester, visto in foto, ipotesi.
- Controlli automatici: capi di uno stesso componente mai uniti, nessun piedino libero, alimentazioni separate.
- **Confronto piazzole della scheda generata / piedini del modello**: ha trovato 42 componenti ruotati, con le reti sul capo sbagliato (`kicad/modello/allinea_rotazioni.py`).

## Componenti mancanti
Tre casi da distinguere:
- **Sede vuota**: piazzole con stagno e niente corpo. Qui 89, header SWD compreso.
- **Nascosto**: sotto un pezzo alto; si deduce dagli stadi ripetuti (R103).
- **Doppione nel censimento**: due nomi per lo stesso posto. Convertire le vecchie coordinate in mm e cercare il vicino entro 0,8 mm: C106=C104, C117=C110, C118=C201, Q117=D117, Q118=D118.

`check_board_assembly` sulla scheda generata, rispetto alla lettura a occhio (che non e' una verita' misurata): fronte 21 sedi vuote trovate su 22 e nessun falso allarme; retro 47 su 67 e 4 falsi allarmi (R129, R130, R133, R140). Il giro e' stato fatto prima di correggere le rotazioni: da ripetere.

Da aggiungere all'MCP: esito `vuoto` / `montato` / `nascosto` gia' nel modello, prima di generare la scheda; stato "non montato" riportato nello schema come DNP; elenco dei componenti *attesi e non trovati* (quarzo, condensatore dell'LDO, RC di reset, disaccoppiamento).

## Forza bruta a eliminazione (`kicad/modello/risolvi.py`)
Non cerca piste nell'immagine: parte dal circuito e riduce le scelte. I gradi di liberta' sono tre: quale di piu' pezzi uguali fa un certo mestiere, in che verso e' montato, quale piedino del micro comanda cosa.
1. Togliere i pezzi non montati da modello, schema e scheda.
2. Bloccare misure e piste seguite, poi piedini vitali, alimentazioni e bus, stadi ripetuti, scheda di riferimento.
3. Restringere per funzione (ADC solo su piedini ADC, seriale solo su UART).
4. Provare tutti gli scambi e le inversioni fra pezzi uguali, scegliendo il rame piu' corto. Bloccare chi ha margine largo, abbassare la soglia, ripetere.
5. Quel che resta si sceglie comunque, segnato come indovinato, con l'alternativa migliore.

| Passata | Cosa si blocca | Scelte ancora aperte | Bit |
| --- | --- | --- | --- |
| 0 | partenza, solo pezzi montati | 155 | 560 |
| 1 | tester e piste seguite | 149 | 529 |
| 2 | piedini vitali del micro: LDO, reset, 5 V, massa | 144 | 504 |
| 3 | alimentazioni, bus CAN e multiplexer | 129 | 445 |
| 4 | stadi uguali REV, ILL, ACC e scheda di riferimento | 104 | 336 |
| 5 | ingressi analogici: solo i piedini ADC | 99 | 313 |
| 6 | forza bruta, margine di almeno 6 mm | 98 | 308 |
| 7 | forza bruta, margine di almeno 3 mm | 96 | 300 |
| 8 | forza bruta, margine di almeno 1 mm | 51 | 133 |
| 9 | scelta finale (a indovinare) | 0 | 0 |

Controllo sui 24 pezzi gia' ritenuti sicuri: per 21 la posizione attuale e' anche la piu' corta, gli altri 3 perdono al massimo 0,3 mm. Controllo debole: parte di quei pezzi era stata riconosciuta anche dalla vicinanza.

Un indizio visto in foto va bloccato prima degli scambi: senza blocco il criterio del rame corto aveva spostato R169, che le note danno vicino alla pista del piedino 33.

Limiti: funziona solo se la forma del circuito (chi si collega a chi) e' giusta; il rame piu' corto non e' sempre quello vero. Zero gradi di liberta' vuol dire "una sola scelta fatta", non "verificata".

Per l'MCP: comando che accetta blocchi noti, calcola i bit residui, propone alla fine **la misura che toglie piu' bit**, e ripropaga dopo ogni lettura del tester. `generate_*` deve scartare da solo i pezzi non montati e segnare come non usati i piedini liberi; `route_board` non deve riscrivere le regole minime del progetto.

## Cosa non ha funzionato
- **Forza bruta**: per ogni coppia di piazzole entro 5 mm, percorso che attraversa meno solchi scuri, tre passate con filtri da 0,35, 0,6 e 1,0 mm. Non separa le coppie ipotizzate unite dai capi di uno stesso componente (AUC 0,33-0,35; 0,5 = caso). Nessun risultato salvato.
- Inseguimento automatico delle piste: 195 connessioni, molte fra i due capi della stessa resistenza. Scartate.
- Adattamento automatico delle piazzole sul retro: sempre 0, verso specchiato.

## Da correggere nell'MCP
1. Lato posteriore: specchiare impronte e numerazione dei piedini.
2. SOT-23: accettare la rotazione o il lato del piedino singolo.
3. Mai unire due piedini dello stesso componente a due capi durante l'inseguimento.
4. `generate_board_from_model` disegna le piste dal file `.cycle.json`, anche se scartate nel modello, e non disegna i percorsi confermati da `propose_connections_from_photo`: deve fare il contrario.
5. Conservare i punti dei percorsi confermati nel modello (ora resta solo il riquadro).
6. Dopo la generazione, confronto automatico piazzole/modello con correzione della rotazione.
7. Importazione in blocco di reti con livello di certezza e nomi dei capi per lato (sinistra, destra, alto, basso).
8. Falsi via da serigrafia e riflessi; spostamento apparente dei piedini rialzati.
9. Passo "piedini vitali": dato l'MCU, elencare cosa cercare attorno a ogni piedino.
