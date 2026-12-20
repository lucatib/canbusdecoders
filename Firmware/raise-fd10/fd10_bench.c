#include "NUC131.h"

int main(void)
{
    /* FD10: U1.21 (PC.3) to SIT1044 STB. High selects standby. */
    SYS_UnlockReg();
    PC->DOUT |= BIT3;
    SYS->GPC_MFP &= ~SYS_GPC_MFP_PC3_Msk;
    GPIO_SetMode(PC, BIT3, GPIO_PMD_OUTPUT);
    SYS_LockReg();

    for (;;) {
        __WFI();
    }
}
