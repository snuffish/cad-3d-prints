MCU     := attiny1614
F_CPU   := 10000000UL
CC      := avr-gcc
OBJCOPY := avr-objcopy
SIZE    := avr-size

DFP_DIR := .dfp
ifneq ($(wildcard $(DFP_DIR)/gcc/dev/$(MCU)),)
  DFP_FLAGS := -B $(DFP_DIR)/gcc/dev/$(MCU) -isystem $(DFP_DIR)/include
else
  DFP_FLAGS :=
endif

CFLAGS  := -mmcu=$(MCU) $(DFP_FLAGS) -DF_CPU=$(F_CPU) -Os -Wall -Wextra -Werror \
           -ffunction-sections -fdata-sections -std=gnu11
LDFLAGS := -mmcu=$(MCU) $(DFP_FLAGS) -Wl,--gc-sections

TARGET  := lux-mini

.PHONY: all clean flash size fetch-dfp

all: $(TARGET).hex size

$(TARGET).elf: main.c palettes.h
	$(CC) $(CFLAGS) $(LDFLAGS) -o $@ main.c

$(TARGET).hex: $(TARGET).elf
	$(OBJCOPY) -O ihex -R .eeprom $< $@

size: $(TARGET).elf
	$(SIZE) -C --mcu=$(MCU) $< || $(SIZE) $<

# Fetch official Microchip ATtiny_DFP headers & device specs (needed on older avr-libc)
fetch-dfp:
	python3 -c 'import urllib.request,re,zipfile,os; u="https://packs.download.microchip.com/"; h=urllib.request.urlopen(u).read().decode("utf-8","ignore"); p=sorted(set(re.findall(r"Microchip\.ATtiny_DFP\.[\d.]+\.atpack",h)))[-1]; urllib.request.urlretrieve(u+p,"/tmp/attiny_dfp.atpack"); os.makedirs(".dfp",exist_ok=True); z=zipfile.ZipFile("/tmp/attiny_dfp.atpack"); [z.extract(m,".dfp") for m in z.namelist() if m.startswith(("include/","gcc/dev/attiny1614/"))]; print("Installed",p)'

# Requires pymcuprog (pip install pymcuprog) + a USB-UART SerialUPDI adapter
PORT ?= /dev/ttyUSB0
flash: $(TARGET).hex
	pymcuprog write -d $(MCU) -t uart -u $(PORT) -f $(TARGET).hex --erase --verify

clean:
	rm -f $(TARGET).elf $(TARGET).hex
