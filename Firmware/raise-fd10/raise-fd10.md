# Firmware Raise RZ-FD10

Copia di lavoro basata su smartgauges/canbox, target VW-NC03 con Nuvoton NUC131.

Il codice e il binario vw_nc03.bin sono per la VW-NC03. L'adattamento per la Ford Kuga e la verifica dei GPIO della RZ-FD10 sono ancora da fare. Il binario incluso serve come riferimento per la scheda VW.

Il Makefile di riferimento è Makefile_vw_nc03.

## Primo target FD10

Compilazione con GNU Make e GNU Arm Embedded: make fd10-bench.bin

Il programma tiene PC.3 (U1 pin 21) alto per lasciare il SIT1044 in standby.
CAN RX PD.6 (17) e TX PD.7 (18) sono verificati nello schema e rimangono
inattivi in questa build. UART e GPIO delle uscite restano ai valori di reset.
Mancano ancora il profilo CAN Kuga 2010 e la verifica su scheda.
