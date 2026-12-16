#include <stdint.h>

#define I2C_CR1_START (1u<<8)
#define I2C_CR1_STOP  (1u<<9)
#define I2C_CR1_ACK   (1u<<10)
#define I2C_SR1_SB    (1u<<0)
#define I2C_SR1_ADDR  (1u<<1)
#define I2C_SR1_BTF   (1u<<2)
#define I2C_SR1_RXNE  (1u<<6)
#define I2C_SR1_TXE   (1u<<7)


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

typedef struct{
    volatile uint32_t SR;
    volatile uint32_t DR;
    volatile uint32_t BRR;
    volatile uint32_t CR1;
    volatile uint32_t CR2;
    volatile uint32_t CR3;
    volatile uint32_t GTPR;

}  USART_t;

typedef struct {
    volatile uint32_t CTRL;
    volatile uint32_t LOAD;
    volatile uint32_t VAL;
    volatile uint32_t CALIB;
} STK_t;

#define GPIOA ((GPIO_t *)0x40010800u)
#define GPIOB ((GPIO_t *)0x40010C00u)
#define GPIOC ((GPIO_t *)0x40011000u)
#define RCC ((RCC_t *)0x40021000u)
#define I2C1 ((I2C_t *)0x40005400u)
#define USART1 ((USART_t *)0x40013800u)
#define STK ((STK_t *)0xE000E010u)


static int wait_sr1(uint32_t mask)   // 0 = done, -1 = t
{
    uint32_t t = 100000;
    while (!(I2C1->SR1 & mask)) { if (--t == 0) return -1; }
    return 0;
}
static int usart1_wait_sr(uint32_t mask)
{
    uint32_t t = 100000;
    while(!(USART1->SR & mask)) { if(--t == 0) return -1;}
    return 0;
}

void systick_init(void)
{
    STK->CTRL = ((1<<2)| 1);
    (void)STK->CTRL;
}

void systick_100hz(void)
{
    STK->VAL = 0u;
    STK->LOAD = 79999u;// 100 HZ = 8 *10^6 (N) -> N-1 = 8 * 10^4 -1  = 79999
}


void i2c1_init(void)
{   
      
    RCC->APB2ENR &= ~(1u<<3);
    RCC->APB2ENR |= (1u<<3);

    
    RCC->APB1ENR &= ~(1u<<21);
    RCC->APB1ENR |= (1u<<21); //I2C1 Clock Enable

    GPIOB->CRL &= ~(0xFFu<<24);  
    GPIOB->CRL |= (0xFFu<<24); // Configure low level registers, Alternate Function Output Open-Drain CNF1=1 CNF0=1 MODE[0:1] = 1 1


    I2C1 -> CR1 &= ~(1u); //CCR/TRISE=9 are writable only while PE= 0 (RM0008) 
    I2C1 -> CR2 &= ~(0x3F);  // FREQ[5:0] = 0b001000
    I2C1 -> TRISE &= ~(0x3F); // TRISE = FREQ + T_pclk1 = 8 + 1 = 9 


    I2C1 -> CR2 |= (1u<<3);  // FREQ[5:0] = 0b001000
    I2C1 -> CCR |= (0x28); // CCR = 40  ->  40 * 1/8MHZ = 5000ns
    I2C1 -> TRISE |= (0x09); // TRISE = FREQ + T_pclk1 = 8 + 1 = 9 
    I2C1 -> CR1 |= (1u); //Peripheral Enable  
}

int8_t i2c1_read_reg(uint8_t dev, uint8_t reg, uint8_t *out)
{
    I2C1 -> CR1 |= I2C_CR1_ACK;
    I2C1 -> CR1 |= I2C_CR1_START;

    if(wait_sr1(I2C_SR1_SB)) {return -1;}// READ START (SB)
    I2C1 -> DR = ((dev << 1) | 0);

    if(wait_sr1(I2C_SR1_ADDR)) {return -1;}// READ ADDR 
    (void) I2C1 -> SR2;
   
    if(wait_sr1(I2C_SR1_TXE)) {return -1;} // READ TXE
    I2C1 -> DR = (reg);
    if(wait_sr1(I2C_SR1_BTF)) {return -1;}
    I2C1 -> CR1 |= I2C_CR1_START;
    if(wait_sr1(I2C_SR1_SB)) {return -1;} // READ START (SB)
    I2C1 -> DR = ((dev << 1) | 1);
    if(wait_sr1(I2C_SR1_ADDR)) {return -1;} // READ ADDR
    I2C1 -> CR1 &= ~I2C_CR1_ACK;
    (void) I2C1 -> SR2;
    I2C1 -> CR1 |= I2C_CR1_STOP;
    
    if(wait_sr1(I2C_SR1_RXNE)) {return -1;}
    *out= (I2C1 -> DR);
    return 0;
    
}

int8_t i2c1_read_burst(uint8_t dev, uint8_t reg, uint8_t *buf, uint8_t n)
   {
    if(n < 2) {return -1;}
    I2C1 -> CR1 |= I2C_CR1_ACK;
    I2C1 -> CR1 |= I2C_CR1_START;

    if(wait_sr1(I2C_SR1_SB)) {return -1;}// READ START (SB)
    I2C1 -> DR = ((dev << 1) | 0);

    if(wait_sr1(I2C_SR1_ADDR)) {return -1;}// READ ADDR 
    (void) I2C1 -> SR2;
   
    if(wait_sr1(I2C_SR1_TXE)) {return -1;} // READ TXE
    I2C1 -> DR = (reg);
    if(wait_sr1(I2C_SR1_BTF)) {return -1;}
    I2C1 -> CR1 |= I2C_CR1_START;
    if(wait_sr1(I2C_SR1_SB)) {return -1;} // READ START (SB)
    I2C1 -> DR = ((dev << 1) | 1);
    if(wait_sr1(I2C_SR1_ADDR)) {return -1;} // READ ADDR
    (void) I2C1 -> SR2;

    for(int i=0 ; i<n-1; i++)
    {
        if(wait_sr1(I2C_SR1_RXNE)) {return -1;}
        buf[i] = (I2C1 -> DR);
    }

    I2C1 -> CR1 &= ~I2C_CR1_ACK;
    I2C1 -> CR1 |= I2C_CR1_STOP;
      
    if(wait_sr1(I2C_SR1_RXNE)) {return -1;}
    buf[n-1] = (I2C1 -> DR);
    return 0;
}

int8_t i2c1_write_reg(uint8_t dev, uint8_t reg, uint8_t val)
{
    I2C1->CR1 |= I2C_CR1_ACK;
    I2C1->CR1 |= I2C_CR1_START;
    
    if(wait_sr1(I2C_SR1_SB)) {return -1;}
    I2C1 -> DR = ((dev <<1 ) | 0 );
    if(wait_sr1(I2C_SR1_ADDR)){return -1;}
    (void) I2C1 -> SR2;

    if(wait_sr1(I2C_SR1_TXE)){return -1;}
    I2C1 -> DR = (reg);
    
    if(wait_sr1(I2C_SR1_TXE)){return -1;}
    I2C1 -> DR = val;
    if(wait_sr1(I2C_SR1_BTF)){return -1;}
    I2C1 -> CR1 |= I2C_CR1_STOP;
    return 0;
}

void usart1_init(void)
{
    RCC->APB2ENR |= ((1u<<14)|(1u<<2));

    GPIOA->CRH &= ~(1u<<6);
    GPIOA->CRH |= ((1u<<5) | (1u<<4) | (1u<<7));


    USART1->CR1 = (1u<<13); //UE bit
    USART1->CR2 = (0);
    USART1->CR3 = (0);  //(1<<7);
    USART1->BRR = 0x45; // 8 000 000 / (16 * 115200)  = 4.3403 = 4 + 16*0.3403 = 4 + 5.4 ~= 4 + 5 -> 8e6/ (16 * 4.3125) = 115942 hata = 115942/115200 * 100 
    USART1->CR1 |= (1u<<3); //TE bit
}

void usart1_putc(char c)
{
    if(usart1_wait_sr(1u<<7)){return;}
    USART1->DR = (uint32_t)(uint8_t)c;
}

void usart1_put_i32(int32_t v)
{
    char buf[11];
    int n=0;
    uint32_t u;

    if(v<0){ usart1_putc('-'); u = (uint32_t)(-v); }
    else {u = (uint32_t)v;}

    if(u==0){usart1_putc('0'); return;}

    while(u>0){
        buf[n++]= (char)('0'+ (u%10));
        u/=10;
    }
    while(n>0) {usart1_putc(buf[--n]);}
}

void usart1_gyro(int32_t gx, int32_t gy, int32_t gz)
{
   usart1_put_i32(gx); usart1_putc(',');
   usart1_put_i32(gy); usart1_putc(',');
   usart1_put_i32(gz); usart1_putc('\n');
}

void SystemInit(void)
{
  
    
}
volatile uint8_t g_pwr_before, g_pwr_after;
volatile int8_t  g_status;
volatile int32_t g_gx,g_gy,g_gz;
volatile uint8_t g_whoami_ok, g_wake_ok, g_burst_ok;


int main(void)
{
    uint8_t tmp;
    uint8_t out;
    int8_t r;
    uint8_t buf[6];
    systick_100hz();
    systick_init();
    i2c1_init();
    usart1_init();
    {
        r = i2c1_read_reg(0x68, 0x75, &out);
        if(r==0 && out==0x68)
        {
            g_whoami_ok = 1;
        }
    }
    {
    g_status  = i2c1_read_reg (0x68, 0x6B, &tmp);
    g_pwr_before = tmp;
    g_status |= i2c1_write_reg(0x68, 0x6B, 0x01);
    g_status |= i2c1_read_reg (0x68, 0x6B, &tmp);
    g_pwr_after = tmp;

    if(g_status == 0 && g_pwr_after == 0x01)
    {
        g_wake_ok = 1;
    }
    }

    for (volatile uint32_t i = 0; i < 400000; i++) { }

    {
        r = i2c1_read_burst(0x68, 0x43, buf,6);
        g_gx = (int16_t)((buf[0] << 8) | buf[1]);
        g_gy = (int16_t)((buf[2] << 8) | buf[3]);
        g_gz = (int16_t)((buf[4] << 8) | buf[5]);
        if(r == 0)
        {
            g_burst_ok =1;
        }
    }

    while (1) {
         while(!(STK->CTRL & (1u<<16))){}

        r = i2c1_read_burst(0x68, 0x43, buf,6);
        g_gx = (int16_t)((buf[0] << 8) | buf[1]);
        g_gy = (int16_t)((buf[2] << 8) | buf[3]);
        g_gz = (int16_t)((buf[4] << 8) | buf[5]);
        if(r == 0)
        {
            g_burst_ok =1;
        }

         usart1_gyro(g_gx,g_gy,g_gz);
    }
    
}
