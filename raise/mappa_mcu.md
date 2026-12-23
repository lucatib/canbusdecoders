# Piedini del micro per il firmware

Generata dal risultato di `kicad/modello/risolvi.py`. Solo le righe "tester" sono misurate.
Il firmware deve tenere le assegnazioni in una sola tabella, cosi' un'ipotesi sbagliata si corregge in un punto.
Prima di pilotare un'uscita "a indovinare", misurarla.

| Piedino | Funzione | Verso | Certezza |
| --- | --- | --- | --- |
| 2 | MUX S0 |  | note e foto |
| 3 | MUX S1 |  | note e foto |
| 6 | ILL | J2.5 | come la VW-NC03 |
| 7 | ACC | J2.6 | come la VW-NC03 |
| 9 | cicalino |  | indizio incerto dalle note, alternativa 8 |
| 10 | LDO_CAP | C109 | vista |
| 11 | VDD 5 V |  | tester |
| 12 | VSS |  | datasheet |
| 13 | RX radio | J2.13 | come la VW-NC03 |
| 14 | TX radio | J2.16 | come la VW-NC03 |
| 16 | quarto stadio J2.12 |  | a indovinare, alternativa 15 |
| 17 | CAN RX | SIT1044T 4 | tester |
| 18 | CAN TX | SIT1044T 1 | tester |
| 21 | CAN standby | SIT1044T 8 | tester |
| 25 | uscita J2.10 |  | a indovinare, alternativa 24 |
| 27 | REV | J2.8 | come la VW-NC03 |
| 28 | PARK | J2.7 | come la VW-NC03 |
| 29 | SWDIO | foro 2 | tester |
| 30 | SWCLK | foro 4 | tester |
| 31 | AVSS | foro 3 | tester |
| 32 | ingresso analogico | J2.9 via R163(102) | a indovinare, vista solo la zona delle piste, alternativa 34 |
| 33 | ingresso analogico | J2.20 via R169(103), Q121, R168(103) | R169 vicino alla pista vista, resto a indovinare, alternativa 35 |
| 34 | ingresso analogico | J2.11 via R162(102) | a indovinare, vista solo la zona delle piste, alternativa 32 |
| 35 | ingresso analogico | J2.15 via R171(103), R150(101) | a indovinare, vista solo la zona delle piste, alternativa 36 |
| 36 | ingresso analogico | J2.19 via R172(103), R940(101) | a indovinare, vista solo la zona delle piste, alternativa 35 |
| 40 | AVDD (con il 39) |  | foto |
| 44 | abilita 8 V |  | a indovinare, alternativa 45 |
| 46 | nRESET | R175, C120, foro 5 | tester sul foro |

Liberi o ignoti: 1, 4, 5, 8, 15, 19, 20, 22-24, 26, 41-43, 45, 47, 48. Il 45 e il 47 hanno una pista visibile, quindi non sono davvero liberi. 37 e 38 vanno a sedi vuote.
