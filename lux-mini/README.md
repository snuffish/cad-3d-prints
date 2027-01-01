# Lux-Mini (Build A)

An open-hardware, drop-in-sized custom LED microlight inspired by the **GloFX Lux 2.0 Microchip**.

## Specs
- **Board size:** `18.0 × 30.0 mm`, 2-layer FR4, `1.0 mm` thickness (recommended) or `0.8 mm`
- **MCU:** `ATtiny1614-SSNR` (SOIC-14, 16 KB Flash, 2 KB SRAM, 256 B EEPROM, < 1 µA Power-Down sleep)
- **Power:** `2× CR1616` stacked in a bottom-side `Keystone 3012` 16 mm SMD retainer → `MCP1703AT-3302E/CB` 3.3 V LDO (max 16 V input, 2 µA $I_q$)
- **LED:** `5 mm` clear Common-Anode RGB LED driven at **25.0 kHz hardware PWM** (`TCA0`) for tear-free spinning POV trails
- **Features:** 34 colors + Blank, 3-color custom palette slots, 9 Lux 2.0 display modes, 4 brightness levels, 1-mode lock, factory reset, EEPROM persistence across battery swaps
- **Programming:** 3 exposed 2.54 mm SMD pads (`UPDI`, `GND`, `3V3`) on the top rear edge

## Folder Layout
- `hardware/lux-mini.kicad_pro` — KiCad 7+ project with JLCPCB-friendly 2-layer DRC rules
- `hardware/lux-mini.kicad_sch` — Complete schematic (verified netlist)
- `hardware/lux-mini.kicad_pcb` — Routed 2-layer PCB (0 unconnected nets, 0 clearance violations)
- `hardware/LuxMini.pretty/` — Custom footprints (`Keystone 3012` retainer & `UPDI` SMD pads)
- `hardware/production/lux-mini-gerbers.zip` — Ready-to-upload Gerbers + Excellon drill files
- `hardware/production/lux-mini-bom.csv` — Full Bill of Materials with MPNs
- `hardware/production/lux-mini-pos.csv` — Component placement file (CPL)
- `hardware/previews/` — Rendered schematic & PCB front/back PNGs
- `firmware/` — Complete C firmware (`main.c`, `palettes.h`, `Makefile`, pre-built `lux-mini.hex`)
- `scripts/` — Reproducible Python generators for schematic & PCB

## Flashing Firmware
Connect a cheap USB-to-UART adapter wired as a **SerialUPDI** programmer (TX → 4.7 kΩ → RX → `UPDI` pad, plus `3V3` and `GND`) — **with the CR1616 batteries removed**:

```bash
pip install pymcuprog
cd firmware
make flash PORT=/dev/ttyUSB0
```
