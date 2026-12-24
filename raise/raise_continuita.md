# Misure di continuità sulla scheda Raise (da compilare)

Per ogni pin dei due connettori scrivi a cosa arriva, usando il tester in continuità a scheda spenta e scollegata. Poi, a scheda alimentata a 12 V da banco e senza bus collegato, annota la tensione a riposo verso massa. Massa: il filo o il pin che suona verso il contatto negativo del connettore di alimentazione.

Chip utili: SIT1044T (transceiver CAN, in alto a destra), MCU QFP-48, i due 4558D ai lati dell'header a 5 fori.

## Connettore a 20 pin (2x10, in alto)
Orientamento: scheda con il lato saldature verso l'alto, connettore in alto (20 pin) o in basso (16 pin) come nella foto frontale. Riga R1 = quella con il pad quadrato, se presente; colonna C1 = lato sinistro.

| Posizione | Collegato a (chip e pin, o altro) | Tensione a riposo (scheda alimentata) | Note |
| --- | --- | --- | --- |
| R1-C1 |  |  |  |
| R1-C2 |  |  |  |
| R1-C3 |  |  |  |
| R1-C4 |  |  |  |
| R1-C5 |  |  |  |
| R1-C6 |  |  |  |
| R1-C7 |  |  |  |
| R1-C8 |  |  |  |
| R1-C9 |  |  |  |
| R1-C10 |  |  |  |
| R2-C1 |  |  |  |
| R2-C2 |  |  |  |
| R2-C3 |  |  |  |
| R2-C4 |  |  |  |
| R2-C5 |  |  |  |
| R2-C6 |  |  |  |
| R2-C7 |  |  |  |
| R2-C8 |  |  |  |
| R2-C9 |  |  |  |
| R2-C10 |  |  |  |

## Connettore a 16 pin (2x8, in basso)
Orientamento: scheda con il lato saldature verso l'alto, connettore in alto (20 pin) o in basso (16 pin) come nella foto frontale. Riga R1 = quella con il pad quadrato, se presente; colonna C1 = lato sinistro.

| Posizione | Collegato a (chip e pin, o altro) | Tensione a riposo (scheda alimentata) | Note |
| --- | --- | --- | --- |
| R1-C1 |  |  |  |
| R1-C2 |  |  |  |
| R1-C3 |  |  |  |
| R1-C4 |  |  |  |
| R1-C5 |  |  |  |
| R1-C6 |  |  |  |
| R1-C7 |  |  |  |
| R1-C8 |  |  |  |
| R2-C1 |  |  |  |
| R2-C2 |  |  |  |
| R2-C3 |  |  |  |
| R2-C4 |  |  |  |
| R2-C5 |  |  |  |
| R2-C6 |  |  |  |
| R2-C7 |  |  |  |
| R2-C8 |  |  |  |

## Header a 5 fori non montato
| Foro | Collegato a | Tensione a riposo |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |

## Header a 5 fori: SWD confermato, MCU compatibile con Nuvoton NUC131 / NUC130 / NUC140 (2026-12-20)
Misure di continuità dell'utente (1 = foro quadrato), tutte e cinque coerenti con i datasheet in `../datasheet/nuvoton/` (LQFP48):

| Foro | Pin MCU | Funzione |
| --- | --- | --- |
| 1 (quadrato) | 11 | VDD, uscita dell'LDO |
| 2 | 29 | SWDIO (ICE_DAT) |
| 3 | 31 | GND (AVSS) |
| 4 | 30 | SWCLK (ICE_CLK) |
| 5 | 46 | nRESET |

Attenzione: sul connettore SWD a 6 pin degli ST-Link Discovery il 2 è SWCLK e il 4 è SWDIO, quindi qui sono invertiti: collegare per nome, non per posizione. Il modello esatto si sa leggendo l'ID.

Confermati col tester anche MCU 17 (CAN0_RXD) -> SIT1044T pin 4, MCU 18 (CAN0_TXD) -> SIT1044T pin 1 e la massa sul pin 1 (pad quadrato) del connettore a 20 pin. Da provare: MCU 12 -> massa.

## Orientamento del connettore a 20 pin
Guardando il connettore dal lato dove si innesta la spina, il pin 1 (massa, confermato dall'utente) è in alto a sinistra. Coincide con la foto: pad quadrato nella fila interna, a destra nella vista fronte della scheda. Con la numerazione dell'RZ-FD69 (non confermata sulla nostra) la fila in alto è 1, 3, 5... 19 e quella in basso 2, 4, 6... 20; confermati col tester 3 in alto = CANH (SIT1044T pin 7) e 4 in basso = CANL (pin 6). Pin 2 (sotto l'1) = 12 V, confermato dall'utente. Pin 1-4 coincidono quindi con l'RZ-FD69.

Ingresso 12 V (verificato dall'utente): pin 2 -> diodo in serie anti-inversione -> 100 uF 16 V verso massa; un secondo diodo in inverso tra 12 V e massa. Quale dei due sia il M7 sul fronte e quale quello sul retro non è stato detto; nello schema il secondo diodo è disegnato a monte, sul pin 2.

SIT1044T pin 3 (VCC) -> 5 V (rete `VDD_5V`, la stessa dell'MCU), confermato col tester verso il foro 1 dell'header. SIT1044T pin 2 e MCU 12 (VSS) -> massa: messi nello schema dai datasheet, non misurati.

SIT1044T pin 8 (STB) -> MCU 21 (PC.3, GPIO), continuità misurata dall'utente: lo standby è quindi comandabile dal firmware (STB alto = standby). Non ancora misurato il livello ad auto chiusa.

Seriale: il pin 16 del connettore a 20 va all'MCU 14 con 100 Ohm in serie, per questo non suonava in continuita'. Il transistor sul retro segnato A in `foto/raise_fd10_seriale_transistor.png` non suona con il pin 16 (tester) e la sua funzione resta da trovare.

## Ingressi ADC dell'MCU, seguiti sulle foto (non misurati)
Coordinate sulle foto raddrizzate `foto/raise_fd10_fronte_raddrizzato.png` e `..._retro_raddrizzato.png` (quest'ultima non specchiata), dimezzate, vista fronte.

| Pin MCU | Canale | Dove va |
| --- | --- | --- |
| 32 | ADC0 | via, retro, risale fino al via (313,726) sul bordo del cicalino; componente lì mezzo coperto, seguito incerto |
| 33 | ADC1 | via, retro, via (275,992) accanto alla resistenza da 10k (252,1010) |
| 34, 35, 36 | ADC2, ADC3, ADC4 | piste sul fronte che spariscono sotto il cicalino |
| 37 | ADC5 | retro, pad vuoto (187,1025): componenti non montati |
| 38 | ADC6 | retro, pad vuoto (178,885): componenti non montati |
| 39 | ADC7/VREF | unito al 40 (AVDD) e all'alimentazione MCU: riferimento, non ingresso |

Da misurare: MCU 32-36 verso i pin dei connettori, anche attraverso resistenze da 10k.

## LDO `3201-50` (SOT-89), vista fronte, piedini a sinistra
Numerazione dall'alto: 1, 2, 3; la linguetta è il piedino 2. Confermato dall'utente: 1 (in alto) = GND, foro 1 dell'header = uscita 5 V. Probabile 2 = ingresso, 3 = uscita (`foto/raise_fd10_ldo_pin.png`): la linguetta sta su un'isola di rame separata dalla massa e il 3 va a un condensatore. Datasheet non trovato; altri SOT-89 hanno un ordine diverso. Da confermare: il 3 (in basso) suona con il foro 1 dell'header.

Prima di collegare un programmatore: misurare la tensione del foro 1 a scheda alimentata. L'LDO è marcato `3201-50` (5 V secondo l'utente; non risulta una misura a scheda alimentata), e questi MCU lavorano fino a 5,5 V. Solo lettura: se il chip è protetto, lo sblocco richiede la cancellazione totale e il firmware originale si perde.

## Pin 1 dell'MCU dalla foto 4K (2026-12-20)
Un triangolo serigrafato sul PCB sta in basso a destra del QFP-48 (foto fronte, scheda con i connettori in alto/in basso come in `foto/raise_fd10_fronte_4k.jpg`), accanto all'ultimo pin del lato destro. Se segna il pin 1 e la numerazione è antioraria standard: pin 1-12 salgono sul lato destro, 13-24 vanno verso sinistra sul lato alto, 25-36 scendono sul lato sinistro, 37-48 vanno verso destra sul lato basso. Non verificato con il tester (massa/alimentazione).
Header a 5 fori: foro quadrato a sinistra, poi 4 fori tondi, sotto l'MCU (lato basso), con tracce che scendono verso i pin del lato basso e sinistro.

## Ipotesi dalle foto, nello schema con il punto di domanda (non misurate)
- MCU 2 e 3 -> due resistenze da 1k -> TPW4052 pin 10 e 9 (S0, S1). Quale delle due vada a S0 non è certo.
- 12 V dopo diodo e 100 uF -> `5R1` (5,1 Ohm) -> LDO pin 2; LDO pin 3 -> `VDD_5V` (dedotto: il pin 1 è massa e il 2 è la linguetta).
- 78M08 -> 8 V per operazionali e multiplexer: solo supposto, pista non seguita.
- MCU 9 (UART1_TXD) -> base del transistor sul retro (punto A, Q113). Nello schema Q113 comanda Q120, quindi l'uscita del pin 7.

## Conclusioni sul connettore a 20 pin (2026-12-24)
Giro di misure chiuso. Modello, schema e PCB sono aggiornati. I nomi delle funzioni 6-10 vengono dalle schede simili: il tester conferma il collegamento, non la funzione.

| Pin | Arriva a | Funzione | Certezza |
| --- | --- | --- | --- |
| 1, 2 | massa, 12 V | alimentazione | misurato |
| 3, 4 | SIT1044T 7 e 6 | CANH, CANL | misurato |
| 5 | ponticello R155 (0 Ohm) | ignota: non e' 12 V, 5 V, il pin 10 o il piedino 3 di Q101, Q103, Q105, Q107, Q108 | solo il ponticello |
| 6 | Q105 | uscita ACC | misurato fino al transistor |
| 7 | R165 (100 Ohm), Q120 | uscita freno (RZ-FD69) o parcheggio (VW-NC03) | misurato fino al transistor |
| 8 | Q101 | uscita retromarcia | misurato fino al transistor |
| 9 | 100 Ohm, 1k verso 5 V, 1k verso MCU 36 | ingresso tasti al volante | misurato fino all'MCU |
| 10 | Q103 | uscita luci | misurato fino al transistor |
| 13 | 100 Ohm, Q119, MCU 13 | seriale dalla radio | misurato fino all'MCU |
| 16 | 100 Ohm, MCU 14 | seriale verso la radio | misurato fino all'MCU |
| 20 | piazzole vuote | probabilmente non usato | misurato, non cercato altrove |
| 11 | nessun collegamento nei punti provati | forse non usato | non provato |
| 12, 14, 17, 18 | non cercati a fondo | NC sulla RZ-FD69 | ignoto |
| 15, 19 | nello schema 100 Ohm e 10k verso MCU 34 e 35 | AD1 e AD2 sulla RZ-FD69 | ipotesi |

Restano aperti: chi pilota il cicalino, a cosa servono Q107, Q108, Q111, Q112 e Q114, i piedini dell'MCU che comandano le uscite, l'origine di VBIAS (U5.3), R152 e tutto il connettore a 16 pin.

## Correzioni dello schema dalle foto (2026-12-24, non misurate)
Seguite a occhio: la verifica automatica del percorso non le ha confermate fino in fondo.

| Pezzo | Cosa si vede | Cosa resta aperto |
| --- | --- | --- |
| R164 (100 Ohm) | le due piste partono dallo stesso capo destro: una va a un via sotto J2, l'altra a un posto vuoto | niente, misurati tutti e due i capi (sotto). Tolta da LDO_CAP, che vuole solo il suo condensatore |
| R174 (22k) | la pista scende lungo U2 ed entra nel rame di massa dei pin 6-8 | l'altro capo. Tolto da U5.3: da dove nasce VBIAS non e' noto |
| R148 (22k) e R153 (1k) | uniti da una pista che passa accanto al foro di fissaggio | nello schema sono in serie fra Q119 piedino 3 e il nodo della base, come sulla VW-NC03 |
| R152 (22k) | niente di certo | tutti e due i capi |

Misure col tester (2026-12-24, scheda scollegata):

| Da | A | Letto | Conferma |
| --- | --- | --- | --- |
| J2.13 | Q119 piedino 2 | 100 Ohm | ingresso seriale dalla radio su Q119 attraverso 100 Ohm (quale resistenza e' un'ipotesi: R145) |
| Q119 piedino 3 | MCU 13 | suona | uscita di Q119 diretta sull'MCU: R153 (1k) non e' in serie |
| J2.16 | MCU 14 | 100 Ohm | trasmissione verso la radio con soli 100 Ohm in serie: Q107 e Q114 non sono su questa linea |
| R164 capo destro | J2.16 | non suona | R164 non e' la resistenza da 100 Ohm della trasmissione |
| R164 capo destro | J2.9 | suona | R164 (100 Ohm) e' in serie al pin 9, SWC1 sulla RZ-FD69 |
| R164 capo sinistro | J2.1 (massa) | non suona | non e' a massa, anche se in foto sembra immerso nel rame intorno |
| R164 capo sinistro | R162 e R163, capi destri | suona | dopo i 100 Ohm il pin 9 si divide sulle due resistenze da 1k |
| 5 V (foro 1 dell'header) | R162 capo sinistro | suona | R162 (1k) tira il pin 9 a 5 V; R163 capo sinistro non suona, quindi e' il ramo del segnale |
| R163 capo sinistro | MCU 36 | suona | ingresso completo: J2.9, 100 Ohm, 1k verso 5 V, 1k verso MCU 36 |
| J2.11 | MCU 32, 33, 34, 35 | nessuna lettura (in Ohm) | il pin 11 non e' un ingresso come il 9 su questi piedini |
| J2.11 | R149, R150, R158, tutti i capi | non suona | nessun collegamento trovato per il pin 11, forse non usato: non provato |
| R155 (ponticello 0 Ohm) | J2.5 | suona | il ponticello arriva al pin 5 (ILL sulla VW-NC03) |
| J2.6 | Q105 piedino 3 | suona | uscita sul pin 6 (ACC sulla VW-NC03 e sulla RZ-FD69), come nello schema |
| J2.8 | Q101 piedino 3 | suona | uscita sul pin 8 (retromarcia sulla VW-NC03 e sulla RZ-FD69), come nello schema |
| J2.10 | Q103 piedino 3 | suona | il pin 10 (ILL sulla RZ-FD69) e' l'uscita di Q103 |
| J2.5 | J2.10 | non suona | due reti separate: R155 non e' unita a Q103 piedino 3; da trovare chi pilota il pin 5 |
| J2.5 | piedino 3 di Q101, Q103, Q105, Q107, Q108 | non suona | il pin 5 non e' l'uscita di uno di questi transistor |
| R155 (pin 5) | R5 (12 V), tutti e due i capi; foro 1 dell'header (5 V) | non suona | il pin 5 non e' ne' 12 V ne' 5 V; la sua origine resta aperta |
| Q108 piedino 3 | D3 anodo (diodo rosso in vetro) | suona | l'uscita di Q108 passa dal diodo |
| D3 catodo | J2.5, 7, 11, 12, 14, 15, 17, 18, 19, 20 | non suona | l'uscita di Q108 non va a uno di questi pin |
| D3 catodo | R159 capo destro | suona | Q108, diodo e 1k in serie; massa, 12 V, R158 e R160 non suonano |
| R159 capo sinistro | R158 capo sinistro | suona | la linea prosegue su R158 (100 Ohm); R160 e Q107 piedino 3 non suonano, quindi Q107 non e' direttamente su questo nodo |
| R158 capo destro | massa | suona | R158 porta il nodo a massa con 100 Ohm: non e' una linea LIN o K-Line; funzione della catena Q108 aperta |
| J2.7 | R131 e R132, tutti i capi; Q111 e Q112 piedino 3 | non suona | il pin 7 non va a questi stadi |
| R131 capo sinistro (visto dal retro) | J2.5, 11, 12, 14, 15, 17, 18, 19, 20 | non suona | R131 non va a uno di questi pin; destinazione aperta |
| J2.7 | R165 capo destro (fronte, 1206) | suona | il pin 7 passa da R165 |
| R165 capo sinistro | Q120 piedino 3 | suona | Q120 pilota il pin 7 attraverso R165 (freno sulla RZ-FD69, parking sulla VW-NC03) |
| J2.20 | piazzole vuote sul retro, circa x 32-36, y 0-4 mm | suona | il pin 20 va a un componente non montato (NC/ACC-IN sulla RZ-FD69); non cercato altrove |

## Uscita retromarcia e pin 6, seguiti sulle foto (2026-12-20, non misurati)
Percorsi disegnati in `foto/raise_fd10_pin6_pin8_percorso.png`. I nomi REV e ACC vengono dalla RZ-FD69.

| Pin del 20 poli | Arriva a | Confidenza |
| --- | --- | --- |
| 8 (REV?) | pista sul retro -> via -> terminale 3 di Q101, stadio sinistro (x 520) | media-alta |
| 6 (ACC?) | pista sul retro -> via -> terminale 3 di Q105, stadio destro (x 855) | media-alta |
| 5 | pista sul retro -> via vicino alla resistenza 0 Ohm dello stadio centrale | bassa |

Prima ipotesi da foto, alternativa al P-MOS dello schema VW: GPIO -> 10k -> NPN `1AM` -> 10k -> base del PNP superiore (22k e condensatore tra base ed emettitore) -> uscita. L'uscita sarebbe quindi un 12 V commutato, attivo con GPIO alto. Emettitore a 12 V e polarità da misurare.
Il via di comando di Q102 (retromarcia) sta sotto il cicalino e quelli degli altri due stadi finiscono sotto l'MCU: il pin del GPIO non si ricava dalle foto.

Da misurare a scheda scollegata: pin 8 - piedino singolo di Q101; pin 6 - piedino singolo di Q105; base di Q102 (attraverso 10k) verso i pin dell'MCU.

Confronto aggiornato e verifiche di PARK, REV e ILL nel [confronto degli schemi](similar_schematics.md#ulteriori-confronti-delle-uscite). I pin 27 e 28 della MCU sono ipotesi VW, non misure Ford.
