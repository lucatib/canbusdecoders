# Analisi preliminare degli APK TEYES `syu.canbus.apk`

File in `apk/teyes_cc2/` (45.386.400 B, server 2020-10-19) e `apk/teyes_tpro/` (45.880.692 B, server 2021-01-26). Scaricati da cc2.teyes.ru e tpro.teyes.ru. Mai installati né eseguiti. Analisi solo statica con Python, senza decompilatore (java, jadx, apktool non sono installati).

| File | SHA-256 |
| --- | --- |
| teyes_cc2/syu.canbus.apk | 2251d234cf28820825e7058551585854cd3363c6df423bc85d33e880b478f735 |
| teyes_tpro/syu.canbus.apk | 2eb976ea0b3aaf2bc8bad46644f16d5c371083398ad20ade4d7b8d8e9e596aa9 |

## Cosa risulta
- Un solo `classes.dex` (8,0 e 8,5 MB), nessuna libreria nativa `.so`.
- Nessun riferimento a `ttyS*` o `/dev/tty*`. L'app non apre la seriale. Compaiono soltanto la stringa `Baud19200` e la parola `Serial`, probabilmente in codice di libreria.
- Il canale verso il resto del sistema è Binder (AIDL): `com.syu.ipc.IRemoteToolkit`, `IRemoteModule`, `IModuleCallback`, con `com.syu.module.MsToolkitConnection`. Il servizio dall'altra parte è con ogni probabilità `com.syu.ms`, che parla con la MCU. Va confermato.
- Le classi `Callback_<id>_<famiglia>_<auto>` sono il decoder per ciascun protocollo. Ciascuna riceve valori già interpretati e usa identificatori simbolici (`C_ACC`, `C_AIR`, `CAN_UP_*`).
- Le famiglie di protocollo che compaiono nei nomi sono AY, LZ, MCL, OD, RZC, SBD, WC, XFY, XP, ZHTD.
- Classi Ford: 244 nel CC2 e 271 nel TPRO, per esempio nei package `carinfo/ford`, `carinfo/wc2/ford`, `carinfo/xp/ylford`, `carinfo/od/ford/falcon`, `carinfo/bnr/ford`, `carinfo/hechi/fordexplorer`. Il TPRO aggiunge `ODFordPro*` (protocollo OD) e `FordCarSet_RZC2`.
- `RZC` compare nei nomi dei protocolli (`FordCarSet_RZC`, `air_rzc*`). Che corrisponda alla Raise RZ-FD10 è un'ipotesi da verificare.

## Conclusione
Il formato dei byte sulla seriale non sta in questi APK. Sta nella MCU o nel servizio `com.syu.ms`. Queste app servono a capire quali dati e quali comandi esistono per ogni famiglia Ford, non a ricavare le trame UART. Per le trame servono una cattura sulla linea (analizzatore logico) o la MCU.

## Prossimi passi
- Installare un decompilatore (jadx, richiede Java) e leggere `FordCarSet_RZC` e le classi `Callback_*` Ford per ottenere l'elenco dei campi.
- Identificare la famiglia della Raise RZ-FD10 dalla foto della scheda.

## Decompilazione del CC2 (jadx 1.5.7, in `jadx_cc2/`)
Strumenti portatili in `C:\Users\user\tools` (jadx e JRE Temurin 21), installati senza amministratore. Per lanciarli: `JAVA_HOME=...\tools\jre21\jdk-21.0.13.1+2-jre`, poi `tools\jadx\bin\jadx`. Decompilati 2263 file sorgente in 11 secondi, senza risorse (`--no-res`).

- Le classi `module/canbus/Callback_*` Ford sono gusci vuoti (`update(...)` senza corpo).
- L'interfaccia tra app e sistema è a due soli livelli: dal sistema arriva `onNotify(updateCode, ints, flts, strs)`, con i valori in `DataCanbus.DATA[updateCode]`; verso il sistema parte `DataCanbus.PROXY.cmd(tipo, int[] {id, valore}, ...)`.
- Esempi in `carinfo/ford/FordCarSet_RZC.java`: `cmd(1, {163, valore})`, `{171, ...}`, `{174, ...}`, `{175, ...}`, `{173, ...}`, `{166, ...}` e `cmd(4, {a, b})`. Gli `updateCode` letti sono 38-64, per esempio traino, luminosità, unità, luci ambiente, vista posteriore.
- `FinalCanbus.java` elenca i codici numerici dei veicoli (per esempio `CAR2_RZC_DaZhong_MQB_E = 655520`). Il modello Ford selezionato in `Canbus Settings` corrisponde a uno di questi codici.
- Conseguenza: i numeri `163`, `171` e gli altri sono id logici scambiati con `com.syu.ms`. La trasformazione in byte UART verso la scatoletta avviene dopo, nel servizio o nella MCU, non in questo APK. Per le trame reali servono `com.syu.ms` (cifrato nell'archivio ATOTO) o una cattura sulla linea.

## Decompilazione del TPRO (`jadx_tpro/`) e confronto
2384 file sorgente. Rispetto al CC2 aggiunge cinque classi Ford: `Callback_0452_OD_Ford_PRO`, `Air_0452_OD_Ford_PRO`, `ODFordProCarSet`, `ODFordProTireAct` e `FordCarSet_RZC2`, un secondo profilo Raise-Ford che usa updateCode diversi (6-16 invece di 38-64). Le altre classi Ford comuni differiscono per versione, per esempio `FordCarSet_RZC` ha 193 righe diverse.

**Codici veicolo (`FinalCanbus`).** I 16 bit bassi del codice sono il numero del protocollo, gli altri la variante: `CAR_452_OD_Ford_PRO = 8454596` dà 452 e variante 129; `CAR_XP1_FordF150 = 311` dà 311 e variante 0; `CAR_SBD_Ford_LieYing = 328078` dà 398 e variante 5. Questo numero coincide con quello in `Callback_0398_SBD_FORD_LIEYING` e simili. È una regola ricavata dai valori, non documentata.

**Profili Ford con prefisso RZC** (probabilmente Raise, ipotesi da verificare): `CAR_RZC_07_12Mengdiou` (Mondeo), `CAR_RZC_13_20Mengdiou`, `CAR_RZC_Focus2019`, `CAR_RZC_NewFiestar`, `CAR_RZC_Ford_Transit`, `CAR_RZC_XP1_Focus2015`, `CAR_RZC_XP1_OldFiestar`. Il modello esatto della tua Ford non è ancora noto.
