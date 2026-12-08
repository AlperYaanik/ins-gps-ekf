.RECIPEPREFIX = >

TARGET  = led
CC      = arm-none-eabi-gcc
OBJCOPY = arm-none-eabi-objcopy
SIZE    = arm-none-eabi-size

CPU     = -mcpu=cortex-m3 -mthumb
CFLAGS  = $(CPU) -O0 -g -Wall -Wextra -ffunction-sections -fdata-sections -MMD -MP
ASFLAGS = $(CPU) -g
LDFLAGS = $(CPU) -T STM32F103C8TX_FLASH.ld --specs=nano.specs --specs=nosys.specs -Wl,--gc-sections -Wl,-Map=$(TARGET).map

SRCS = main.c
ASMS = startup_stm32f103c8tx.s
OBJS = $(SRCS:.c=.o) $(ASMS:.s=.o)

all: $(TARGET).elf $(TARGET).bin

$(TARGET).elf: $(OBJS)
> $(CC) $(OBJS) $(LDFLAGS) -o $@
> $(SIZE) $@

$(TARGET).bin: $(TARGET).elf
> $(OBJCOPY) -O binary $< $@

%.o: %.c
> $(CC) $(CFLAGS) -c $< -o $@

%.o: %.s
> $(CC) $(ASFLAGS) -c $< -o $@

-include $(OBJS:.o=.d)

.PHONY: all