# Collegamento seriale tra autoradio e decoder

La radio di destinazione è ATOTO. Modello, versione MCU e sigle dei due decoder sono da identificare. I profili seguenti sono esempi pubblici, da verificare su ciascun decoder.

| Esempio | UART | Trama in esadecimale |
| --- | --- | --- |
| Raise su 8227L, profilo VW | 38400 8N1 | 2E CMD LEN DATI CHECK |
| HiWorld JPF2 | 38400 8N1 | AA 55 LEN CMD DATI CHECK |
| HiWorld, altra variante | da verificare | 5A A5 … |

Nel caso JPF2, LEN conta i byte dati e CHECK è la somma dei byte precedenti modulo 256. La MCU interroga il decoder e passa ad Android dati già interpretati. Verificare se ATOTO usa lo stesso schema. Le classi Ford di TEYES non provano la compatibilità.

## Spegnimento

Per ciascuna scatoletta annotare modello, versione e configurazione. Confrontare in sola lettura le due direzioni seriali, ACC e attività CAN prima e dopo spegnimento, chiusura e risveglio. Registrare tempi e direzione degli ultimi messaggi. Distinguere traffico persistente, risvegli periodici e bus fisicamente bloccato. Non attribuire la causa al firmware senza confronto con il comportamento originale.

## Riferimenti
- [Raise su 8227L](https://github.com/icarome/VwRaiseCanbox)
- [HiWorld e MCU](https://github.com/latonita/hiworld-custom-canbox/blob/main/docs/canbus-architecture.md)
- [Esempi di implementazioni multiprotocollo](https://github.com/smartgauges/canbox)
