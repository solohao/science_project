/*
 * main.c - 3-channel semen electrochemical sensor readout firmware
 *
 * Target: STM32F103C8T6 @ 72 MHz (8 MHz HSE + PLL x9)
 *
 * Blocks used:
 *   - CD4051 1-of-8 mux (PB0..PB2) selects one of three WEs.
 *   - LMP91000 (I2C1: PB6=SCL, PB7=SDA) potentiostat / TIA.
 *   - ADC1 channel 0 (PA0) samples LMP91000 VOUT.
 *   - USART1 (PA9=TX, PA10=RX) prints CSV results.
 */

#include "stm32f10x.h"
#include <stdio.h>
#include <stdint.h>
#include <string.h>

#define SYSCLK          72000000UL
#define BAUDRATE        115200UL

/* LMP91000 7-bit I2C address */
#define LMP91000_ADDR   0x48

/* Nominal LMP91000 TIA gain and reference */
#define TIA_GAIN_OHM    350000.0f
#define V_REF           2.5f
#define VDD_ANA         3.3f

/* Placeholder calibration: concentration = current / slope + offset.
 * Replace these constants with values obtained from your enzyme electrodes. */
static const float SLOPE[3] = { 5.0e-9f, 2.0e-9f, 1.0e-9f }; /* A per unit */
static const float OFFSET[3] = { 0.0f, 0.0f, 0.0f };
static char out_str[128];

static void clock_init(void);
static void gpio_init(void);
static void adc_init(void);
static void usart1_init(void);
static void i2c1_init(void);
static int  i2c_write(uint8_t dev, uint8_t reg, uint8_t val);
static void lmp91000_init(void);
static void mux_select(uint8_t ch);
static uint16_t adc_read(void);
static void usart1_send(char c);
static void usart1_send_str(const char *s);
static void delay_ms(uint32_t ms);

int main(void)
{
    clock_init();
    gpio_init();
    usart1_init();
    i2c1_init();
    lmp91000_init();
    adc_init();

    usart1_send_str("3-channel semen electrochemical sensor start\r\n");

    while (1)
    {
        for (uint8_t ch = 0; ch < 3; ch++)
        {
            mux_select(ch);
            delay_ms(10);          /* mux settling */

            uint16_t adc = adc_read();
            float vout   = (float)adc * VDD_ANA / 4095.0f;
            float i_sens = (vout - V_REF) / TIA_GAIN_OHM;
            float conc   = (i_sens / SLOPE[ch]) + OFFSET[ch];

            snprintf(out_str, sizeof(out_str),
                     "CH%d,ADC=%4u,VOUT=%.4fV,ISENS=%.3eA,CONC=%.4f\r\n",
                     (int)(ch + 1), adc, vout, i_sens, conc);
            usart1_send_str(out_str);

            delay_ms(500);         /* measurement interval */
        }
    }
}

static void clock_init(void)
{
    /* Enable HSE and wait */
    RCC->CR |= RCC_CR_HSEON;
    while (!(RCC->CR & RCC_CR_HSERDY));

    /* Flash latency for 72 MHz */
    FLASH->ACR |= FLASH_ACR_LATENCY_2;

    /* APB1 = 36 MHz, APB2 = 72 MHz, AHB = 72 MHz, ADC prescaler /6 */
    RCC->CFGR |= RCC_CFGR_PPRE1_DIV2 | RCC_CFGR_HPRE_DIV1 | RCC_CFGR_ADCPRE_DIV6;

    /* PLL = HSE * 9 = 72 MHz */
    RCC->CFGR |= RCC_CFGR_PLLMULL9 | RCC_CFGR_PLLSRC_HSE;
    RCC->CR   |= RCC_CR_PLLON;
    while (!(RCC->CR & RCC_CR_PLLRDY));

    /* Switch to PLL */
    RCC->CFGR |= RCC_CFGR_SW_PLL;
    while ((RCC->CFGR & RCC_CFGR_SWS) != RCC_CFGR_SWS_PLL);
}

static void gpio_init(void)
{
    /* Enable clocks for GPIOA, GPIOB, GPIOC, ADC1, USART1, I2C1, AFIO */
    RCC->APB2ENR |= RCC_APB2ENR_IOPAEN | RCC_APB2ENR_IOPBEN |
                    RCC_APB2ENR_IOPCEN | RCC_APB2ENR_ADC1EN |
                    RCC_APB2ENR_USART1EN | RCC_APB2ENR_AFIOEN;
    RCC->APB1ENR |= RCC_APB1ENR_I2C1EN;

    /* PA0: analog input for ADC */
    GPIOA->CRL &= ~GPIO_CRL_MODE0;
    GPIOA->CRL &= ~GPIO_CRL_CNF0;

    /* PA9: USART1 TX (alternate push-pull, 50 MHz)
       PA10: USART1 RX (input floating) */
    GPIOA->CRH = (GPIOA->CRH & 0xFFFF00FF) |
                 (0x0B << 4) |             /* PA9 AF push-pull */
                 (0x04 << 8);              /* PA10 input floating */

    /* PB0..PB2: mux A/B/C, push-pull 2 MHz */
    GPIOB->CRL = (GPIOB->CRL & 0xFFFFF000) | 0x00000222;

    /* PB6/PB7: I2C1 SCL/SDA, alternate open-drain 50 MHz */
    GPIOB->CRL = (GPIOB->CRL & 0x00FFFFFF) | 0xFF000000;
}

static void usart1_init(void)
{
    /* 72 MHz / 115200 = 625 (0x0271) */
    USART1->BRR = 0x0271;
    USART1->CR1 = USART_CR1_TE | USART_CR1_UE;
}

static void usart1_send(char c)
{
    while (!(USART1->SR & USART_SR_TXE));
    USART1->DR = c;
}

static void usart1_send_str(const char *s)
{
    while (*s)
    {
        usart1_send(*s++);
    }
}

static void i2c1_init(void)
{
    I2C1->CR1 = 0;
    I2C1->CR2 = 36;          /* APB1 = 36 MHz */
    I2C1->CCR = 180;         /* 100 kHz standard mode */
    I2C1->TRISE = 37;
    I2C1->CR1 |= I2C_CR1_PE; /* Enable I2C1 */
}

static int i2c_write(uint8_t dev, uint8_t reg, uint8_t val)
{
    uint32_t timeout;

    /* Start */
    I2C1->CR1 |= I2C_CR1_START;
    timeout = 100000;
    while (!(I2C1->SR1 & I2C_SR1_SB) && timeout--);
    if (!timeout) return -1;

    /* Device address + write */
    I2C1->DR = (dev << 1);
    timeout = 100000;
    while (!(I2C1->SR1 & I2C_SR1_ADDR) && timeout--);
    if (!timeout) return -2;
    (void)I2C1->SR1;
    (void)I2C1->SR2;

    /* Register address */
    I2C1->DR = reg;
    timeout = 100000;
    while (!(I2C1->SR1 & I2C_SR1_TXE) && timeout--);
    if (!timeout) return -3;

    /* Data */
    I2C1->DR = val;
    timeout = 100000;
    while (!(I2C1->SR1 & I2C_SR1_TXE) && timeout--);
    if (!timeout) return -4;

    /* Stop */
    I2C1->CR1 |= I2C_CR1_STOP;
    return 0;
}

static void lmp91000_init(void)
{
    /* Put LMP91000 in amperometric 3-electrode mode with 350 kOhm TIA gain.
     * These values are typical; verify against the LMP91000 datasheet. */
    i2c_write(LMP91000_ADDR, 0x10, 0x06); /* TIACN: TIA gain 350 kOhm */
    i2c_write(LMP91000_ADDR, 0x11, 0xC0); /* REFCN: internal 2.5 V ref, zero bias */
    i2c_write(LMP91000_ADDR, 0x12, 0x03); /* MODECN: 3-lead amperometric */
}

static void mux_select(uint8_t ch)
{
    /* CD4051: C=PB2, B=PB1, A=PB0; INH tied low in hardware */
    uint8_t bits = ch & 0x07;
    uint16_t odr = GPIOB->ODR & 0xFFF8;
    GPIOB->ODR = odr | bits;
}

static void adc_init(void)
{
    /* ADC1 clock from APB2 divided by 6 -> 12 MHz max */
    RCC->APB2ENR |= RCC_APB2ENR_ADC1EN;

    ADC1->CR2 |= ADC_CR2_ADON;
    delay_ms(1);

    /* Calibration */
    ADC1->CR2 |= ADC_CR2_CAL;
    while (ADC1->CR2 & ADC_CR2_CAL);

    /* Longest sample time for channel 0, single conversion */
    ADC1->SMPR2 |= (7 << 0);
    ADC1->SQR1   = 0;
    ADC1->SQR3   = 0;
}

static uint16_t adc_read(void)
{
    ADC1->CR2 |= ADC_CR2_SWSTART;
    while (!(ADC1->SR & ADC_SR_EOC));
    uint16_t val = (uint16_t)(ADC1->DR & 0x0FFF);
    ADC1->SR &= ~ADC_SR_EOC;
    return val;
}

static void delay_ms(uint32_t ms)
{
    while (ms--)
    {
        for (volatile uint32_t i = 0; i < 7200; i++);
    }
}
