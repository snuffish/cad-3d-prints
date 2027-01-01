# Custom Lux-Chip Hardware Architecture & BOM

An engineering blueprint for building your own version of the **GloFX Lux 2.0 Microchip** (as used in the 3-LED Ion Orbit, Gel Gloves, and Remix GloCap). This guide covers the baseline physics of flow-art microlights, **custom vs. drop-in form factors**, all **3 power architectures**, all **5 feature tiers**, and **3 concrete reference BOMs** you can take straight into KiCad.

---

## 1. Baseline: What Makes a Lux 2.0 Tick (and the 4 Hidden Traps)

A stock GloFX Lux 2.0 is deceptively simple on the surface: one RGB LED, one tactile button, one tiny MCU with non-volatile memory, and an X-clip holding two stacked CR1616 coin cells. Making one that actually looks and performs *better* than stock in a spinning orbit comes down to avoiding four classic traps:

> [!IMPORTANT]
> **Trap 1 — PWM Frequency vs. Spinning POV Trails**
> Standard addressable LEDs like `WS2812B` (~400 Hz PWM) and `SK6812` (~1.2 kHz PWM) look fine standing still, but in an orbit spinning at 15–30 rev/s, slow PWM tears blended colors (cyan, purple, white, pastels) into ugly separated dots.
> - **Fix:** Drive discrete RGB LEDs using hardware timer PWM at **20–40 kHz** (or a high-frequency constant-current driver like `LP5009` at 29 kHz). That keeps blended colors silky-smooth while letting firmware create razor-sharp *intentional* strobes, ribbons, and tracers.

> [!WARNING]
> **Trap 2 — 2× CR1616 Voltage vs. MCU Absolute Maximums**
> Two fresh CR1616 cells in series deliver **6.0–6.4 V open-circuit** — enough to instantly kill a standard 3.3 V or 5.5 V max MCU if connected directly. Meanwhile, their high internal resistance (~25–40 Ω per cell, ~60–80 Ω stacked) causes voltage to sag sharply under load, which acts as crude current limiting in cheap chips.

> [!TIP]
> **Trap 3 — Sleep Current ("Battery Drain Protection")**
> A CR1616 holds only ~50–55 mAh. Even a sloppy 100 µA quiescent draw drains fresh batteries dead in **3 weeks** sitting in a drawer. Aim for **< 1–2 µA total off-current** (MCU deep sleep + nanopower LDO + zero pull-up leaks) so cells last years on standby.

> [!CAUTION]
> **Trap 4 — Centripetal G-Force in a Spinning Orbit**
> At radius $r = 25\text{ mm}$ spinning at $20\text{ rev/s}$ ($\omega \approx 126\text{ rad/s}$):
>
> $$a_c = \omega^2 r \approx (126)^2 \times 0.025 \approx 395\text{ m/s}^2 \approx 40g$$
>
> Fast wraps and whips easily hit **50–90g**. That means:
> 1. Standard ±16g wearable accelerometers (`LIS2DW12`, `BMA400`) **saturate** on an orbit perimeter.
> 2. Heavy coin-cell clips or loose batteries fly out unless retention runs perpendicular to centrifugal force (why GloFX uses an X-clip).
> 3. Rotational imbalance creates vibration — keep heavy parts (battery, USB connector) symmetrical or near the center of rotation.

---

## 2. Form Factor: Custom PCB & Housing vs. Drop-In Ion Orbit Chip

| Constraint | Custom PCB & Housing (Primary) | Drop-In GloFX Ion Orbit / Microlight Shell |
| --- | --- | --- |
| **PCB Envelope** | Flexible (e.g., 20×28 mm per chip, or a single ~65 mm circular/tri-lobe orbit PCB) | Tight: ~17–18 mm wide × 24–26 mm long, 0.8–1.0 mm PCB thickness |
| **Height Stackup** | Flexible (8–14 mm total housing) | Strict: ~5.5–6.5 mm total including 2× CR1616 stack (3.2 mm) + clip + SMD parts |
| **LED Orientation** | Top + Bottom dual-sided SMD, edge-mount, or custom optics/diffusers | Single 5 mm clear RGB LED protruding out the front nose (or front-edge SMD) aligned with shell lens |
| **Button Placement** | Anywhere ergonomic (center hub or flush dome) | Must sit centered on top PCB face directly beneath the Ion Orbit's "Pro-Click" actuator |
| **Battery & Charging** | Pouch LiPo + USB-C or magnetic/pogo dock, OR coin cells | Effectively locked to **2× CR1616** (or an ultra-thin ~401220 LiPo + flush pogo pads; no room for USB-C) |
| **Sync Between 3 LEDs** | Hardwired (unified PCB), BLE/2.4 GHz, or IR | IR optical transfer or BLE (tight antenna keepout!) |
| **Orbit Balance** | Can put 1 central battery + 3 symmetrical LEDs for near-zero wobble | Must match weight of all 3 identical chips within ±0.2 g |

### Key Takeaway for Custom Housing
If you are designing your own orbit housing anyway, you actually have **two great mechanical topologies**:
1. **Modular 3-Chip System** (like Lux 2.0): Three identical independent boards that can move between your orbit, gloves, whip caps, or poi.
2. **Unified 1-PCB Orbit** (custom orbit only): One circular/triangular 65 mm board holding **1 MCU, 1 central LiPo, 1 USB-C port, 1 center-mounted IMU, and 3 (or 6 dual-sided) RGB LEDs**. It is lighter, better balanced, cheaper to build than 3 smart chips, and gets **0 µs LED-to-LED sync** for free.

---

## 3. Power Architecture — All 3 Directions

```mermaid
flowchart LR
    subgraph P1["P1: 2x CR1616 (6.0V nominal)"]
        B1["2x CR1616 in series\n(6.4V max, ~55mAh)"] --> LDO1["High-Vin LDO\nMCP1702-3302 (2uA Iq)\nor HT7333 (3.5uA Iq)"]
        LDO1 --> Rail1["3.3V Rail\n(MCU + Logic)"]
        B1 --> LED1["RGB LEDs + Resistors\n(or from 3.3V Rail)"]
    end

    subgraph P2["P2: 1S LiPo + Charger (3.7V nominal)"]
        USB["USB-C or\nPogo Pads (5V)"] --> CHG["Charger IC\nBQ25180 (I2C, 15nA off)\nor MCP73831 (40-50mA)"]
        CHG <--> B2["Protected LiPo\n(70-400mAh)"]
        CHG --> LDO2["Nanopower LDO\nTPS7A0233 (25nA Iq)"]
        LDO2 --> Rail2["3.3V Rail\n(MCU + RF + IMU)"]
        B2 --> LED2["RGB LEDs via NFETs\nor Constant-Current Driver"]
    end

    subgraph P3["P3: Single Coin Cell (CR2032 / LIR2032)"]
        B3["1x CR2032 (3.0V, 220mAh)\nor LIR2032 (3.6V, 45mAh)"] --> BST["Boost (CR2032 only)\nTPS61098 (3.3-3.6V)\nDirect/LDO for LIR2032"]
        BST --> Rail3["3.3-3.6V Rail\n(MCU + RGB LEDs)"]
    end
```

### Tradeoff Comparison

| Metric | P1: 2× CR1616 (Stock Style) | P2: Rechargeable 1S LiPo | P3a: 1× CR2032 (3 V) | P3b: 1× LIR2032 (3.6 V) |
| --- | --- | --- | --- | --- |
| **Voltage Range** | 6.4 V fresh → ~4.0 V dead | 4.2 V full → 3.3 V cutoff | 3.1 V fresh → 2.4 V dead | 4.2 V full → 3.0 V cutoff |
| **Capacity** | ~50–55 mAh | 70–150 mAh (per-chip) / 300–500 mAh (unified) | ~220 mAh | ~40–45 mAh |
| **Internal Resistance** | High (~60–80 Ω stacked) | Very low (< 0.3 Ω) | Medium (~15–30 Ω) | Low–Med (~1–3 Ω) |
| **Blue/Green LED Drive** | Strong ($V_{\text{bat}} > V_f$) | Excellent & consistent | **Poor without boost IC** ($V_f \approx 2.9\text{–}3.2\text{ V}$) | Good (no boost needed) |
| **Runtime (typical strobe)** | 10–20 hours | 10–40+ hours | 25–45 hours (with boost) | 3–6 hours |
| **Peak Brightness** | Medium (ESR-limited) | **Very High** (can push 100+ mA bursts) | Low–Medium | Medium–High |
| **Supports BLE + IMU?** | Marginal (needs 100 µF cap; RF peaks sag cell) | **Yes, ideal** | Yes (with bulk cap & boost) | Yes, short runtime |
| **Drop-in Ion Orbit Fit?** | **Yes (native)** | Only with tiny 401220 cell + pogo pads | No (20 mm dia > 16 mm slot) | No (20 mm dia) |
| **Running Cost / Hassle** | Ongoing coin-cell waste | Plug in or dock to charge | Cheap, ubiquitous cells | External coin charger needed |

> [!TIP]
> **Critical detail for tiny LiPos (P2):** Never charge a 70–100 mAh pouch at 500 mA — stick to **0.5C–1C (35–80 mA)**! Use either `BQ25180` (I²C-programmable down to 5 mA, built-in power path, 15 nA shutdown / 3.2 µA ship mode, 8-ball WCSP) or `MCP73831` / `LP4060` (tiny SOT-23-5, set `R_PROG` to ~20 kΩ for 50 mA) paired with a LiPo pouch that has an integrated protection PCM (`DW01A` + MOSFETs).

---

## 4. Feature Tiers — All 5 Directions & What Each Entails

### Feature 1 — Lux 2.0 Baseline (1 Button, 1 RGB LED, Palettes, Modes, Memory)
- **What it does:** 34+ colors + Blank, 1–3 color custom slots (or expanded 8-color slots), 9+ strobe/ribbon/morph/tracer patterns, brightness scaling, 1-mode lock, chip lock, < 0.5 s power-off, and non-volatile storage across battery swaps.
- **Hardware:**
  - **MCU:** `ATtiny1616` (VQFN-20, 3×3 mm, 16 KB Flash, 256 B EEPROM, 100 nA Power-Down sleep, 1-pin UPDI programming, ~\$0.70) or `STM32U031` / `STM32L010` (QFN-20, 3×3 mm, ~300 nA Stop sleep, ~\$0.90). *(Note: ultra-cheap `CH32V003` at ~\$0.15 works too, but its ~9 µA standby drains coin cells ~30× faster.)*
  - **Button:** Low-profile SMD dome switch (e.g., Panasonic `EVQ-P7` or C&K `PTS810`, 4.2×3.2 mm) wired to an external interrupt pin to wake MCU from deep sleep.
  - **LED Drive:** 3 hardware PWM channels (24–32 kHz, 10–12 bit with gamma table) driving R/G/B cathodes via current-limiting resistors (or small NFETs if > 20 mA/channel).
- **Overhead:** Minimal — ~8–10 total components, tiny 2-layer PCB, works on **any** power option.

### Feature 2 — Spin / Motion-Reactive Modes (Accelerometer / IMU)
- **What it unlocks:** Speed-reactive color shifts, strobe frequency locked to spin RPM, brightness boost during fast whips, stall/toss detection (flash on catch or zero-G freefall!), and tap-to-change-mode.
- **Hardware choices (crucial orbit vs. glove split):**
  - **For Gloves / Low-G or Center-Mounted Unified Orbit PCB:** `LIS2DW12` (LGA-12, 2×2 mm, ±16g, **50 nA power-down**, 0.38–9 µA active, ~\$1.60) or `BMA400` (±16g, 4 µA).
  - **For Perimeter-Mounted Orbit Chips (High-G!):** `H3LIS100DL` or `H3LIS331DL` (LGA-16, 3×3 mm, **±100g / ±200g / ±400g**, 10 µA low-power mode, ~\$2.50–\$3.50). Because radial acceleration scales with $\omega^2 r$, a ±100g sensor directly measures spin RPM cleanly all the way past 30 rev/s without saturating!
  - **Optional Gyro (Unified Orbit center only):** `LSM6DSV16X` (±4000 dps = up to ~11 rev/s) or `BMI270` (±2000 dps = ~5.5 rev/s). Great for gloving wrist rotation, but even high-range gyros saturate during hard orbit spins — radial high-G acceleration is actually a *better* spin speedometer for orbits.
- **Overhead:** +1 IC + 2 bypass caps, I²C bus (2 pins + pull-ups), +\$1.60–\$3.50 BOM, +10–50 µA active current (negligible vs. LEDs; < 1 µA when sleeping).

### Feature 3 — Wireless Sync & Phone Control (BLE / 2.4 GHz / IR)
Three distinct sub-options depending on budget, size, and power:

| Method | Parts Added | Phone Control? | Chip-to-Chip Sync | Power Needs | Complexity |
| --- | --- | --- | --- | --- | --- |
| **BLE + 2.4 GHz SoC** (`nRF52833` / `nRF52820` / `nRF54L15`) | Replaces MCU + 32 MHz XTAL + ceramic chip antenna (`2450AT18A100`) + 3–4 RF passives | **Yes (Web Bluetooth / mobile app)** | **Sub-ms sync** via Nordic ESB / BLE beacons | **LiPo strongly preferred** (5–8 mA TX peaks) | Medium–High (4-layer PCB recommended, 6×10 mm antenna keepout) |
| **Infrared (IR) Optical** | 1× 940 nm SMD IR LED (`VSMY1940X`) + 1× IR receiver (`TSOP37238` or photodiode) | No (chip-to-chip or USB dongle) | Clone/sync by holding chips face-to-face ("conjuring" / mode-sharing) | Works on **CR1616** | Low (+\$0.50, 2-layer PCB, zero RF compliance) |
| **Hardwired (Unified Orbit PCB)** | None (all 3 LEDs on one MCU) | Combine with BLE or USB | **0 µs perfect sync** | Any | Lowest |

> [!NOTE]
> If you want BLE on a compact PCB without designing an RF matching network from scratch, pre-certified micro-modules like **Raytac `MDBT50Q-512K`** (nRF52833, 10.5×15.5 mm) or **u-blox `ANNA-B112`** (nRF52832, 6.5×6.5 mm SiP with built-in antenna!) save huge layout risk for a small footprint penalty.

### Feature 4 — Easier Pattern Programming (USB / Web Configurator / BLE)
Single-button programming (click 34 times to pick color #29) is the #1 pain point of stock microlights. Three clean upgrades:
1. **Web Bluetooth Configurator (with BLE SoC):** Open a static web app in Chrome/Edge (or Bluefy on iOS), drag-and-drop color palettes, draw custom strobe timelines, and flash all 3 chips wirelessly in 1 second. Best user experience.
2. **USB-C + WebSerial / WebUSB:** Use an MCU with native USB (`nRF52820`, `nRF52833`, `STM32U083`, or `RP2040`/`RP2350`). Plugging in USB-C both charges the LiPo and mounts a WebSerial configurator — no phone app or RF antenna needed.
3. **Magnetic / Pogo-Pin Dock:** Put 4 flush gold pads (`VBUS`, `GND`, `TX/SWDIO`, `RX/SWCLK` or `D+`/`D-`) on the back of each chip. Chips stay sealed, tiny, and dust/sweat-resistant; drop all 3 into a 3D-printed dock to charge and program them together.

### Feature 5 — Brighter / Dual-Sided LED Output
- **Single-sided vs. Dual-sided:** Putting one SMD RGB LED on the **Top** and one on the **Bottom** of the PCB (back-to-back) eliminates the "dark side" when an orbit flips or tilts — massive visual upgrade in real performances!
- **LED package picks:**
  - *Drop-in classic:* **5 mm water-clear 4-pin RGB LED** (common anode, 20–30 mA/ch, tight 20–30° beam).
  - *Compact SMD:* **Cree `CLVBA-FKA`** (PLCC-4, 3.2×2.8 mm, super vivid colors, 120° wide viewing angle) or **Everlight `19-337`** (1.6×1.6 mm ultra-tiny) or **OSRAM `LRTB GVSG`** (3.5×3.5 mm).
  - *High-output (LiPo only):* **Lumileds `LUXEON 3535L` / `3535 RGB`** or **Cree `XLamp XQ-E` / `PLCC-6`** driven at 60–150 mA peak pulses (since strobe duty cycle is 10–35%, thermal dissipation stays cool while perceived brightness jumps 3–5×!).
- **LED Driver upgrade:** Instead of plain resistors (where brightness drops as the battery discharges and Red shifts differently from Blue), use a **TI `LP5009`** (9-channel I²C constant-current driver, QFN-16 3×3 mm, **29 kHz internal PWM**, 12-bit logarithmic dimming, ~\$1.20) or **`LP5018`** (18 channels — drives **6 RGB LEDs** = 3 dual-sided positions on a unified orbit PCB from a single tiny chip!).

---

## 5. Three Concrete Reference Builds & BOMs

Here are three complete, coherent architectures you can pick from (or mix) depending on how ambitious you want v1 to be. Prices are rough estimates per unit at qty 10 from DigiKey / Mouser / LCSC (excluding PCB fab).

### Build A — "Lux-Mini" (Drop-In Compatible / Ultra-Simple)
*Best if you want a direct drop-in for a GloFX Ion Orbit or standard glove shells, dirt-cheap to build 10+ chips, and rock-solid reliability.*

- **Power:** P1 (2× CR1616)
- **Features:** F1 (Full Lux 2.0+ engine) + optional F3-IR (chip-to-chip mode cloning)
- **Size:** ~17 × 25 mm, 2-layer 0.8 mm PCB

| Qty | Role | Recommended Part | Package | Est. Unit Cost |
| --- | --- | --- | --- | --- |
| 1 | MCU (16 KB Flash, 256 B EEPROM, 100 nA sleep) | `ATtiny1616-MNR` | VQFN-20 (3×3 mm) | \$0.75 |
| 1 | High-$V_{\text{in}}$ Low-$I_q$ LDO (3.3 V, max 13.2 V, 2 µA $I_q$) | `MCP1702T-3302E/CB` | SOT-23-3 | \$0.55 |
| 1 | RGB LED (front-mounted) | 5 mm Clear Common-Anode RGB (or `CLVBA-FKA`) | 5 mm TH / PLCC-4 | \$0.45 |
| 1 | Tactile Button | `PTS810 SJM 250 SMTR LFS` | SMD 4.2×3.2 mm | \$0.25 |
| 1 | Dual CR1616 Battery Retainer | Keystone `3018` / custom X-clip | SMD | \$0.65 |
| 1 | Passives (3× LED resistors, 2× 1 µF caps, 100 nF) | 0402 / 0603 SMD | — | \$0.25 |
| *(opt)* | IR Cloning Pair | `VSMY1940X` + `TSOP37238` | SMD | \$0.70 |
| **Total** | | | | **~\$2.90–\$3.60 / chip** |

---

### Build B — "Lux-Pro Modular" (Custom Rechargeable Smart Chip)
*Best if you want 3 modular chips that also work in gloves/whips, with phone control, wireless sync, spin-reactive patterns, and dual-sided brightness.*

- **Power:** P2 (1S 80–120 mAh LiPo + pogo-pad or USB-C charging)
- **Features:** F1 + F2 (High-G Accel) + F3 (BLE + 2.4 GHz sync) + F4 (Web Bluetooth + USB/pogo) + F5 (Dual-sided RGB + constant-current driver)
- **Size:** ~20 × 28 mm, 4-layer 1.0 mm PCB + custom 3D-printed/SLA housing

| Qty | Role | Recommended Part | Package | Est. Unit Cost |
| --- | --- | --- | --- | --- |
| 1 | BLE + 2.4 GHz + USB SoC (or pre-certified module) | `nRF52833-QDAA` (or `ANNA-B112` SiP) | QFN-40 (5×5 mm) / SiP | \$3.50–\$5.50 |
| 1 | RF Passives + 32 MHz Crystal + Chip Antenna | `2450AT18A100` + 32 MHz 2016 XTAL | SMD | \$1.10 |
| 1 | Nanopower LDO (3.3 V, 25 nA $I_q$) | `TPS7A0233PDBVR` | SOT-23-5 / X2SON | \$0.65 |
| 1 | Small-Cell LiPo Charger (I²C, ship mode, 5–1000 mA) | `BQ25180YBGR` *(or `MCP73831` SOT-23-5)* | WCSP-8 *(or SOT-23-5)* | \$1.15 *(\$0.65)* |
| 1 | 9-Ch Constant-Current LED Driver (29 kHz PWM) | `LP5009RSMR` | VQFN-16 (3×3 mm) | \$1.25 |
| 2 | Dual-Sided High-Brightness SMD RGB LEDs (Top + Bot) | Cree `CLVBA-FKA` or OSRAM `LRTB GVSG` | PLCC-4 / 3535 | \$1.20 |
| 1 | High-G Orbit Accelerometer (±100g) | `H3LIS100DL` *(or `LIS2DW12` for gloves)* | LGA-16 (3×3 mm) | \$2.80 *(\$1.60)* |
| 1 | Protected LiPo Pouch (~80–120 mAh, 401220 / 401525) | 3.7 V LiPo w/ PCM | Pouch | \$2.50 |
| 1 | Tactile Switch + 4-pin Pogo Pads (or USB-C) + Passives | SMD 0402 | — | \$0.90 |
| **Total** | | | | **~\$13–\$17 / chip** *(~\$40–\$50 for 3-LED orbit)* |

---

### Build C — "Unified Ion-Killer Orbit" (Recommended for a Custom Orbit!)
*If your main goal is an orbit (not gloves), combining all 3 LEDs onto **one circular/triangular ~65 mm PCB** beats 3 separate chips on weight, rotational balance, sync accuracy, battery life, and total cost.*

```mermaid
flowchart TD
    USBC["USB-C Port\n(5V Charge + Data)"] --> CHG["BQ25180 Charger\n(150mA charge, 15nA ship)"]
    CHG <--> LIPO["Central 3.7V 350mAh LiPo\n(Centered on spin axis!)"]
    CHG --> LDO["TPS7A0233\n3.3V LDO (25nA Iq)"]
    LDO --> MCU["nRF52833 SoC\n(BLE + USB + Timers)"]
    BTN["1x Center Pro-Click Button"] --> MCU
    IMU["Center IMU + High-G Accel\n(LSM6DSV16X or H3LIS100DL)"] <-->|"I2C / SPI"| MCU
    MCU -->|"I2C"| DRV["LP5018 18-Ch Driver\n(29 kHz PWM, Constant Current)"]
    LIPO -->|"VBAT direct"| DRV
    DRV --> LED1["Position 1 (0 deg)\nTop + Bottom RGB LEDs"]
    DRV --> LED2["Position 2 (120 deg)\nTop + Bottom RGB LEDs"]
    DRV --> LED3["Position 3 (240 deg)\nTop + Bottom RGB LEDs"]
```

| Qty | Role | Recommended Part | Est. Cost (Whole Orbit) |
| --- | --- | --- | --- |
| 1 | BLE + USB SoC (`nRF52833` or `Raytac MDBT50Q` module) | `MDBT50Q-512K` (pre-certified BLE!) | \$5.50 |
| 1 | LiPo Charger + Power Path + Ship Mode | `BQ25180` or `MCP73831` | \$1.15 |
| 1 | Nanopower 3.3 V LDO | `TPS7A0233` | \$0.65 |
| 1 | 18-Channel 29 kHz Constant-Current LED Driver | `LP5018RSMR` (drives 6 RGB LEDs!) | \$1.65 |
| 6 | High-Brightness RGB LEDs (3 positions × Top & Bottom) | Cree `CLVBA-FKA` or `LUXEON 3535` | \$3.60 |
| 1 | Motion / Spin Sensor | `H3LIS100DL` (offset 10 mm) or `LSM6DSV16X` | \$2.80 |
| 1 | Central 3.7 V 300–400 mAh LiPo Pouch (w/ PCM) | 502030 / 402535 LiPo | \$3.00 |
| 1 | USB-C Receptacle + Button + Passives | 16-pin USB-C + SMD 0402 | \$1.50 |
| **Total** | **Entire 3-Position (6-LED) Smart Orbit Electronics** | | **~\$19–\$21 total** |

**Why Build C shines:**
- **Half the cost** of 3 separate smart chips (~\$20 vs. ~\$45).
- **One charge port, one button** (or optional per-spoke buttons), **one BLE connection**.
- **True zero-latency choreography:** chase patterns, rotating rainbows, and POV geometric rings across all 3 spokes stay locked to the exact microsecond.
- **Better spin feel:** putting the battery right on the axis of rotation keeps mass balanced and eliminates wobble.

---

## 6. Firmware & PCB Design Notes (Applies Across All Builds)

1. **Color & Gamma Pipeline:** Store palettes in 8-bit perceptual RGB or HSV, map through a **12-bit gamma ($\gamma \approx 2.2$) lookup table** before feeding PWM / `LP50xx`, and apply per-channel white-balance scaling (Red is usually brighter/lower $V_f$ than Blue/Green).
2. **Strobe & Pattern Engine:** Run a deterministic 1 ms (or 250 µs for crisp Nano Strobe / Hyperstrobe) tick timer that steps a compact bytecode/table pattern (`{color_idx, on_ms, off_ms, blend_rate}`), so users can design arbitrary patterns in a web UI without reflashing firmware!
3. **One-Button State Machine:** Keep GloFX's snappy ergonomics:
   - Short click = next mode
   - Hold 0.4 s = sleep (deep sleep / ship mode)
   - Hold from off (1.5 s) = enter color/mode edit or BLE pairing window (auto-timeout after 60 s so BLE never wastes battery)
   - Hold 6 s = factory reset
4. **DFM & Mechanical Durability:**
   - Use **JLCPCB / PCBWay SMD assembly** for fine-pitch QFN/LGA/WCSP parts (`LP5009`, `BQ25180`, `nRF52833`).
   - Add **test pads / Tag-Connect TC2030** footprint (`SWDIO`, `SWCLK`, `GND`, `VDD`) for flashing without bulky headers.
   - Apply **silicone conformal coating** (or clear resin/polycarbonate shell with O-ring) to survive sweat, festival rain, and concrete drops.
