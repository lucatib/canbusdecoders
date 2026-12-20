#include "NUC131.h"
#include "hw_clock.h"

/* Units are 10 ms. Only an observed ON -> OFF transition starts retention. */
#ifndef FD10_SILENT
#define FD10_SILENT 0
#endif
/* ACC hold after key-off, seconds. Build with -DFD10_ACC_HOLD_S=<n>; 0 disables. */
#ifndef FD10_ACC_HOLD_S
#define FD10_ACC_HOLD_S (10u * 60u)
#endif
static volatile uint32_t acc_hold_ticks = FD10_ACC_HOLD_S * 100u;
#define BUS_IDLE_TICKS (30u * 60u * 100u)
#define BUS_RATE 125000u

/* Implemented in the vendored driver, missing from its public header. */
int32_t CAN_SetRxMsgObjAndMsk(CAN_T *, uint8_t, uint8_t, uint32_t, uint32_t, uint8_t);

enum output { ACC, ILL, PARK, REV, COUNT };
struct signal {
    uint16_t id;
    uint8_t byte, mask, active;
    uint16_t timeout;
    uint16_t pa_pin;
    uint8_t inverted;
};

/* Zero mask and pin disable decoding and drive independently.
 * Candidate PA pins 8,9,12,13 require physical confirmation. */
static const struct signal profile[COUNT] = {
    /* Candidates from the Fiesta Mk5 MS-CAN (125 kbit/s) reverse engineering
     * in riferimenti/Ford-Fiesta-MK5-MS-CAN-bus. NOT verified on a Kuga Mk1.
     * ILL: 0x286 b0 0x80 (parking lights / low beams, one shared LED).
     * PARK: 0x286 b0 0x10 (handbrake).
     * REV: 0x433 b3 0x02 (reverse gear).
     * ACC: 0x285 b0 bits 5-4 hold the key position (Fiesta Mk5 doc lists
     * positions 1-3). Assumed: any non-zero position = ACC on. Unverified;
     * confirm by capture on the Kuga. */
    [ACC]  = {0x285, 0, 0x30, 0, 300, 0, 0},
    [ILL]  = {0x286, 0, 0x80, 0x80, 100, 0, 0},
    [PARK] = {0x286, 0, 0x10, 0x10, 100, 0, 0},
    [REV]  = {0x433, 3, 0x02, 0x02, 100, 0, 0}
};
static volatile uint8_t focus_status;
static volatile uint32_t ticks;
static volatile uint32_t last_rx;
static volatile uint32_t received[COUNT];
static volatile uint8_t asserted[COUNT];
static volatile uint8_t holding;
static volatile uint32_t off_time;
static volatile uint32_t frames;
static volatile uint32_t last_id;

void SysTick_Handler(void)
{
    ticks++;
}

static void decode(uint32_t id, const uint8_t *data, unsigned length)
{
    if (id == 0x433 && length >= 4)
        focus_status = data[3];
    for (unsigned i = 0; i < COUNT; i++) {
        const struct signal *s = &profile[i];
        if (!s->mask || !s->timeout || id != s->id || s->byte >= length)
            continue;
        /* active == 0 means "any bit of mask set". */
        uint8_t v = data[s->byte] & s->mask;
        uint8_t on = s->active ? v == s->active : v != 0;
        if (i == ACC && !on && asserted[i] && ticks - received[i] < s->timeout) {
            off_time = ticks;
            holding = acc_hold_ticks != 0;
        }
        if (i == ACC && on)
            holding = 0;
        asserted[i] = on;
        received[i] = ticks;
    }
}

void CAN0_IRQHandler(void)
{
    STR_CANMSG_T msg;
    if (CAN0->IIDR != 1 || !CAN_Receive(CAN0, 0, &msg))
        return;
    last_rx = ticks;
    frames++;
    last_id = msg.Id;
    /* BSP CAN_ReadMsgObj leaves FrameType unset. Inspect IF2 instead. */
    if (msg.IdType == CAN_STD_ID && !(CAN0->IF[1].ARB2 & CAN_IF_ARB2_DIR_Msk)
        && msg.DLC <= 8)
        decode(msg.Id, msg.Data, msg.DLC);
}

static void update_outputs(void)
{
    if (holding && ticks - off_time >= acc_hold_ticks)
        holding = 0;
    for (unsigned i = 0; i < COUNT; i++) {
        const struct signal *s = &profile[i];
        if (ticks - received[i] >= s->timeout)
            asserted[i] = 0;
        if (!s->pa_pin || !s->mask || !s->timeout)
            continue;
        uint8_t on = asserted[i] || (i == ACC && holding);
        if (on != s->inverted)
            PA->DOUT |= s->pa_pin;
        else
            PA->DOUT &= ~s->pa_pin;
    }
}

static int listen(void)
{
    CLK_EnableModuleClock(CAN0_MODULE);
    SYS_ResetModule(CAN0_RST);
    SYS->GPD_MFP |= SYS_GPD_MFP_PD6_CAN0_RXD;
    if (CAN_SetBaudRate(CAN0, BUS_RATE) != BUS_RATE)
        return 0;
#if FD10_SILENT
    CAN0->CON |= CAN_CON_TEST_Msk;
    CAN0->TEST = CAN_TEST_SILENT_Msk;
    if (!(CAN0->TEST & CAN_TEST_SILENT_Msk))
        return 0;
#else
    SYS->GPD_MFP |= SYS_GPD_MFP_PD7_CAN0_TXD;
#endif
    if (!CAN_SetRxMsgObjAndMsk(CAN0, 0, CAN_STD_ID, 0, 0, TRUE))
        return 0;
    last_rx = ticks;
    CAN_EnableInt(CAN0, CAN_CON_IE_Msk);
    NVIC_EnableIRQ(CAN0_IRQn);
    PC->DOUT &= ~BIT3;
    return 1;
}

void GPCDEF_IRQHandler(void)
{
    PD->ISRC = BIT6;
}

static void standby(void)
{
    /* Called with interrupts masked. Pending RXD wakes WFI even during entry. */
    NVIC_DisableIRQ(CAN0_IRQn);
    SYS->GPD_MFP &= ~(SYS_GPD_MFP_PD6_Msk | SYS_GPD_MFP_PD7_Msk);
    GPIO_SetMode(PD, BIT6, GPIO_PMD_INPUT);
    PD->ISRC = BIT6;
    GPIO_EnableInt(PD, 6, GPIO_INT_FALLING);
    NVIC_EnableIRQ(GPCDEF_IRQn);
    PC->DOUT |= BIT3;
    CLK_DisableModuleClock(CAN0_MODULE);
    SysTick->CTRL = 0;
    SCB->ICSR = SCB_ICSR_PENDSTCLR_Msk;
    while (!(PD->ISRC & BIT6) && (PD->PIN & BIT6))
        CLK_PowerDown();
    SCB->SCR &= ~SCB_SCR_SLEEPDEEP_Msk;
    GPIO_DisableInt(PD, 6);
    NVIC_DisableIRQ(GPCDEF_IRQn);
    NVIC_ClearPendingIRQ(GPCDEF_IRQn);
    NVIC_ClearPendingIRQ(CAN0_IRQn);
}

int main(void)
{
    SYS_UnlockReg();
    /* Candidate mux controls: avoid weak pull-ups feeding an unpowered rail. */
    GPIO_SetMode(PF, BIT4 | BIT5, GPIO_PMD_INPUT);
    GPIO_SetMode(PA, BIT8 | BIT9 | BIT12 | BIT13, GPIO_PMD_INPUT);
    PC->DOUT |= BIT3;
    SYS->GPC_MFP &= ~SYS_GPC_MFP_PC3_Msk;
    GPIO_SetMode(PC, BIT3, GPIO_PMD_OUTPUT);
    /* Keep TXD recessive during setup, standby and all silent operation. */
    PD->DOUT |= BIT7;
    SYS->GPD_MFP &= ~(SYS_GPD_MFP_PD7_Msk | SYS_GPD_MFP_PD6_Msk);
    GPIO_SetMode(PD, BIT7, GPIO_PMD_OUTPUT);
    update_outputs();
    for (unsigned i = 0; i < COUNT; i++)
        if (profile[i].mask && profile[i].timeout && profile[i].pa_pin)
            GPIO_SetMode(PA, profile[i].pa_pin, GPIO_PMD_OUTPUT);
    for (;;) {
        hw_clock_setup();
        SYS_UnlockReg();
        SystemCoreClockUpdate();
        if (SysTick_Config(SystemCoreClock / 100) || !listen())
            NVIC_SystemReset();
        SYS_LockReg();
        __enable_irq();
        for (;;) {
            __WFI();
            __disable_irq();
            update_outputs();
            if (ticks - last_rx >= BUS_IDLE_TICKS && !holding) {
                for (unsigned i = 0; i < COUNT; i++)
                    asserted[i] = 0;
                update_outputs();
                SYS_UnlockReg();
                standby();
                break;
            }
            __enable_irq();
        }
    }
}
