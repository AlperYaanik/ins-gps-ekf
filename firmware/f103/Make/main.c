#include <stdint.h>

typedef struct {
    volatile uint32_t CR; //0x00
    volatile uint32_t CFGR; // 0x04
    volatile uint32_t CIR; //0x08
    volatile uint32_t APB2RSTR; // 0x0C
    volatile uint32_t APB1RSTR; // 0X10
    volatile uint32_t AHBENR; // 0x14
    volatile uint32_t APB2ENR; // 0x18
    volatile uint32_t APB1ENR; // 0x1C
    volatile uint32_t BDCR; // 0x20
    volatile uint32_t CSR; // 0x24
    volatile uint32_t AHBRSTR; // 0x28
    volatile uint32_t CFGR2; // 0x2C
} RCC_t;

typedef struct {
    volatile uint32_t CRL; // 0x00
    volatile uint32_t CRH; // 0x04
    volatile uint32_t IDR; // 0x08
    volatile uint32_t ODR; // 0x0C 
    volatile uint32_t BSRR; // 0x10
    volatile uint32_t BRR; // 0x14
    volatile uint32_t LCKR; // 0x18 
} GPIO_t;

typedef struct {
    volatile uint32_t CR1; // 0x00
    volatile uint32_t CR2; // 0x04
    volatile uint32_t OAR1; // 0x08
    volatile uint32_t OAR2; // 0x0C
    volatile uint32_t DR; // 0x10
    volatile uint32_t SR1; // 0x14
    volatile uint32_t SR2; // 0x18
    volatile uint32_t CCR; // 0x1C
    volatile uint32_t TRISE; // 0x20
} I2C_t;

#define GPIOB ((GPIO_t *)0x40010C00u)
#define GPIOC ((GPIO_t *)0x40011000u)
#define RCC ((RCC_t *)0x40021000u)
#define I2C1 ((I2C_t *)0x40005400u)



void i2c1_init(void)
{   
      
    RCC->APB2ENR &= ~(1u<<3);
    RCC->APB2ENR |= (1u<<3);

    
    RCC->APB1ENR &= ~(1u<<21);
    RCC->APB1ENR |= (1u<<21); //I2C1 Clock Enable

    GPIOB->CRL &= ~(0xFFu<<24);  
    GPIOB->CRL |= (0xFFu<<24); // Configure low level registers, Alternate Function Output Open-Drain CNF1=1 CNF0=1 MODE[0:1] = 1 1


    I2C1 -> CR1 &= ~(1u); //Peripheral Enable 
    I2C1 -> CR2 &= ~(0x3F);  // FREQ[5:0] = 0b001000
    I2C1 -> CCR &= ~(0xCFFu); // CCR = 40  ->  40 * 1/8MHZ = 5000ns
    I2C1 -> TRISE &= ~(0x3F); // TRISE = FREQ + T_pclk1 = 8 + 1 = 9 

    I2C1 -> CR1 |= (1u); //Peripheral Enable 
    I2C1 -> CR2 |= (1u<<3);  // FREQ[5:0] = 0b001000
    I2C1 -> CCR |= (0x28); // CCR = 40  ->  40 * 1/8MHZ = 5000ns
    I2C1 -> TRISE |= (0x11); // TRISE = FREQ + T_pclk1 = 8 + 1 = 9 
}






void SystemInit(void)
{
  
    
}
int main(void)
{
    i2c1_init();
    while (1) {
    }
}
