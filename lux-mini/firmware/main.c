/*
 * Lux-Mini (Build A) Firmware for ATtiny1614
 *
 * Hardware pinout (ATtiny1614 SOIC-14):
 *   PB0 (Pin 9, TCA0 WO0) -> Red LED cathode (via R1 82R)   [active-low via PORT_INVEN]
 *   PB1 (Pin 8, TCA0 WO1) -> Green LED cathode (via R2 22R) [active-low via PORT_INVEN]
 *   PB2 (Pin 7, TCA0 WO2) -> Blue LED cathode (via R3 22R)  [active-low via PORT_INVEN]
 *   PA2 (Pin 12, async)   -> Tactile button to GND (internal pull-up)
 *   PA0 (Pin 10)          -> UPDI programming pad
 *
 * Clock: 10 MHz (20 MHz internal osc / 2), safe across 2.7 V - 5.5 V.
 * PWM:   TCA0 single-slope @ 25.0 kHz (PER = 399) -> zero POV color tearing.
 * Sleep: Power-Down mode (< 1 uA MCU + ~2 uA MCP1702 LDO), wake on PA2 press.
 *
 * Controls (Lux 2.0 inspired):
 *   While ON:
 *     - Short click:     Next display mode (or Off if 1-Mode Lock is enabled)
 *     - Hold 0.4 s:      Turn OFF (enters Power-Down deep sleep)
 *     - Hold 3.0 s:      Toggle 1-Mode Lock (flashes white 2x)
 *     - Hold 6.0 s:      Factory reset to default palette (flashes red 3x)
 *   While OFF:
 *     - Short click:     Turn ON (resumes saved mode & palette)
 *     - Hold 1.0 s:      Enter 3-slot color programming mode (flashes white):
 *                          - Click: advance through 35-color palette
 *                          - Hold 0.6 s: save color to current slot (1 -> 2 -> 3)
 *     - Hold 3.0 s:      Cycle brightness level (High / Med / Low / Practice)
 */

#include <avr/io.h>
#include <avr/interrupt.h>
#include <avr/sleep.h>
#include <avr/eeprom.h>
#include <avr/pgmspace.h>
#include <stdbool.h>
#include <stdint.h>

#include "palettes.h"

/* ---------- Hardware Pin Definitions ---------- */
#define LED_R_bm   PIN0_bm /* PB0 / TCA0 WO0 */
#define LED_G_bm   PIN1_bm /* PB1 / TCA0 WO1 */
#define LED_B_bm   PIN2_bm /* PB2 / TCA0 WO2 */
#define BTN_bm     PIN2_bm /* PA2 (full-async wake pin) */

/* ---------- Timing Constants (1 ms tick via TCB0) ---------- */
#define DEBOUNCE_MS      25U
#define HOLD_OFF_MS     400U
#define HOLD_PROG_MS   1000U
#define HOLD_PICK_MS    600U
#define HOLD_LOCK_MS   3000U
#define HOLD_RESET_MS  6000U

/* ---------- Display Modes (9 Lux 2.0 Modes) ---------- */
typedef enum {
    MODE_SUPER_STROBE = 0,  /* Fast crisp color strobing (10ms on / 12ms off) */
    MODE_LONG_STROBE,       /* Bold long pulses (28ms on / 22ms off)          */
    MODE_NANO_STROBE,       /* Ultra-sharp POV dots (4ms on / 10ms off)       */
    MODE_TRI_RIBBON,        /* Continuous 3-color cycle, zero dark gap        */
    MODE_STRIBBON,          /* Solid base color 1 + fast color 2/3 strobe     */
    MODE_FANTASY,           /* Smooth breathing fade + micro-flicker          */
    MODE_MORPHING,          /* Smooth HSV-like crossfade between slots        */
    MODE_SINGLE_RIBBON,     /* Solid continuous color 1 (max brightness)      */
    MODE_STUTTER_STROBE,    /* Double-tap burst strobe for orbit trails       */
    NUM_MODES
} display_mode_t;

/* ---------- Persistent Config in EEPROM ---------- */
#define CFG_MAGIC 0x4C58U /* "LX" */

typedef struct {
    uint16_t magic;
    uint8_t  mode;
    uint8_t  slots[3];      /* 3 color palette indices (0..34) */
    uint8_t  brightness;    /* 0=100%, 1=65%, 2=35%, 3=15%     */
    uint8_t  one_mode_lock; /* 0=normal 9 modes, 1=single mode */
} lux_config_t;

static lux_config_t EEMEM ee_cfg;
static lux_config_t cfg;

static const uint8_t BRIGHTNESS_SCALE[4] = { 255, 166, 90, 38 };

/* ---------- System Millisecond Tick (TCB0 @ 1 kHz) ---------- */
static volatile uint32_t g_ms = 0;

ISR(TCB0_INT_vect) {
    TCB0.INTFLAGS = TCB_CAPT_bm;
    g_ms++;
}

ISR(PORTA_PORT_vect) {
    /* Clear button interrupt flag on wake from deep sleep */
    PORTA.INTFLAGS = BTN_bm;
}

static uint32_t millis(void) {
    uint32_t t;
    uint8_t sreg = SREG;
    cli();
    t = g_ms;
    SREG = sreg;
    return t;
}

/* ---------- Hardware Initialization ---------- */
static void clock_init(void) {
    /* 20 MHz internal oscillator divided by 2 -> 10 MHz (spec-safe down to 2.7 V) */
    _PROTECTED_WRITE(CLKCTRL.MCLKCTRLB, CLKCTRL_PDIV_2X_gc | CLKCTRL_PEN_bm);
}

static void gpio_init(void) {
    /* Disable digital input buffers on all unused pins to eliminate sleep leakage */
    PORTA.PIN1CTRL = PORT_ISC_INPUT_DISABLE_gc;
    PORTA.PIN3CTRL = PORT_ISC_INPUT_DISABLE_gc;
    PORTA.PIN4CTRL = PORT_ISC_INPUT_DISABLE_gc;
    PORTA.PIN5CTRL = PORT_ISC_INPUT_DISABLE_gc;
    PORTA.PIN6CTRL = PORT_ISC_INPUT_DISABLE_gc;
    PORTA.PIN7CTRL = PORT_ISC_INPUT_DISABLE_gc;
    PORTB.PIN3CTRL = PORT_ISC_INPUT_DISABLE_gc;

    /* Button on PA2: internal pull-up, wake interrupt enabled only before sleep */
    PORTA.DIRCLR = BTN_bm;
    PORTA.PIN2CTRL = PORT_PULLUPEN_bm;

    /* RGB LED pins on PB0/PB1/PB2: output, hardware-inverted for Common Anode */
    PORTB.PIN0CTRL = PORT_INVEN_bm;
    PORTB.PIN1CTRL = PORT_INVEN_bm;
    PORTB.PIN2CTRL = PORT_INVEN_bm;
    PORTB.OUTCLR = LED_R_bm | LED_G_bm | LED_B_bm; /* With INVEN, OUT=0 drives pin HIGH (LED off) */
    PORTB.DIRSET = LED_R_bm | LED_G_bm | LED_B_bm;
}

static void pwm_init(void) {
    /* TCA0 single-slope PWM at 10 MHz / (399 + 1) = 25.0 kHz on PB0/PB1/PB2 */
    TCA0.SINGLE.CTRLA = 0;
    TCA0.SINGLE.PER = PWM_TOP;
    TCA0.SINGLE.CMP0 = 0;
    TCA0.SINGLE.CMP1 = 0;
    TCA0.SINGLE.CMP2 = 0;
    TCA0.SINGLE.CTRLB = TCA_SINGLE_CMP0EN_bm | TCA_SINGLE_CMP1EN_bm |
                        TCA_SINGLE_CMP2EN_bm | TCA_SINGLE_WGMODE_SINGLESLOPE_gc;
    TCA0.SINGLE.CTRLA = TCA_SINGLE_CLKSEL_DIV1_gc | TCA_SINGLE_ENABLE_bm;
}

static void tick_init(void) {
    /* TCB0 periodic interrupt at 1 kHz: 10 MHz / 10000 = 1000 Hz */
    TCB0.CCMP = 9999U;
    TCB0.CTRLB = TCB_CNTMODE_INT_gc;
    TCB0.INTCTRL = TCB_CAPT_bm;
    TCB0.CTRLA = TCB_CLKSEL_CLKDIV1_gc | TCB_ENABLE_bm;
}

/* ---------- LED Output Helpers ---------- */
static uint16_t channel_to_pwm(uint8_t val, uint8_t scale) {
    uint16_t scaled = ((uint16_t)val * (uint16_t)scale) >> 8;
    uint8_t idx = (uint8_t)(scaled >> 2); /* 0..63 */
    return pgm_read_word(&GAMMA6_TO_PWM[idx]);
}

static void led_set_rgb(uint8_t r, uint8_t g, uint8_t b, uint8_t scale) {
    TCA0.SINGLE.CMP0BUF = channel_to_pwm(r, scale);
    TCA0.SINGLE.CMP1BUF = channel_to_pwm(g, scale);
    TCA0.SINGLE.CMP2BUF = channel_to_pwm(b, scale);
}

static void led_set_palette(uint8_t color_idx, uint8_t scale) {
    if (color_idx >= NUM_COLORS) {
        color_idx = 0;
    }
    rgb_t c;
    c.r = pgm_read_byte(&COLOR_PALETTE[color_idx].r);
    c.g = pgm_read_byte(&COLOR_PALETTE[color_idx].g);
    c.b = pgm_read_byte(&COLOR_PALETTE[color_idx].b);
    led_set_rgb(c.r, c.g, c.b, scale);
}

static void led_off(void) {
    TCA0.SINGLE.CMP0BUF = 0;
    TCA0.SINGLE.CMP1BUF = 0;
    TCA0.SINGLE.CMP2BUF = 0;
}

static void delay_ms_busy(uint16_t ms) {
    uint32_t start = millis();
    while ((millis() - start) < ms) {
        /* wait */
    }
}

static void flash_feedback(uint8_t color_idx, uint8_t count) {
    for (uint8_t i = 0; i < count; i++) {
        led_set_palette(color_idx, 200);
        delay_ms_busy(90);
        led_off();
        delay_ms_busy(90);
    }
}

/* ---------- EEPROM Persistence ---------- */
static void config_defaults(void) {
    cfg.magic = CFG_MAGIC;
    cfg.mode = MODE_SUPER_STROBE;
    cfg.slots[0] = 17; /* Blue  (Lux 2.0 default) */
    cfg.slots[1] = 34; /* White (Lux 2.0 default) */
    cfg.slots[2] = 9;  /* Green (Lux 2.0 default) */
    cfg.brightness = 0;
    cfg.one_mode_lock = 0;
}

static void config_save(void) {
    eeprom_update_block(&cfg, &ee_cfg, sizeof(cfg));
}

static void config_load(void) {
    eeprom_read_block(&cfg, &ee_cfg, sizeof(cfg));
    if (cfg.magic != CFG_MAGIC || cfg.mode >= NUM_MODES || cfg.brightness >= 4) {
        config_defaults();
        config_save();
    }
}

/* ---------- Button Debounce Helper ---------- */
static bool button_is_down(void) {
    return (PORTA.IN & BTN_bm) == 0;
}

/* ---------- Power-Down Deep Sleep (< 1 uA MCU) ---------- */
static void enter_deep_sleep(void) {
    /* Wait until user releases button before sleeping so we don't instantly re-wake */
    led_off();
    while (button_is_down()) {
        delay_ms_busy(10);
    }
    delay_ms_busy(DEBOUNCE_MS);

    /* Stop timers and force LED pins HIGH (off, via PORT_INVEN -> OUT=0) */
    TCA0.SINGLE.CTRLA = 0;
    TCB0.CTRLA = 0;
    PORTB.OUTCLR = LED_R_bm | LED_G_bm | LED_B_bm;

    /* Enable low-level async wake interrupt on PA2 */
    PORTA.INTFLAGS = BTN_bm;
    PORTA.PIN2CTRL = PORT_PULLUPEN_bm | PORT_ISC_LEVEL_gc;

    set_sleep_mode(SLEEP_MODE_PWR_DOWN);
    sleep_enable();
    sei();
    sleep_cpu();
    sleep_disable();

    /* Woke up: disable level interrupt and restart timers */
    PORTA.PIN2CTRL = PORT_PULLUPEN_bm;
    PORTA.INTFLAGS = BTN_bm;
    pwm_init();
    tick_init();
}

/* ---------- 9-Mode Pattern Renderer ---------- */
static uint8_t active_slot_count(void) {
    /* Count non-blank slots unless all 3 are blank */
    uint8_t n = 0;
    for (uint8_t i = 0; i < 3; i++) {
        if (cfg.slots[i] != 0) {
            n++;
        }
    }
    return n == 0 ? 1 : n;
}

static uint8_t slot_color(uint8_t idx) {
    return cfg.slots[idx % 3];
}

static void render_mode(uint32_t now_ms) {
    uint8_t scale = BRIGHTNESS_SCALE[cfg.brightness];
    uint8_t c0 = cfg.slots[0];
    uint8_t c1 = cfg.slots[1];
    uint8_t c2 = cfg.slots[2];

    switch ((display_mode_t)cfg.mode) {
        case MODE_SUPER_STROBE: {
            /* 10 ms ON, 12 ms OFF per slot */
            uint32_t step = now_ms / 22U;
            uint8_t phase = (uint8_t)(now_ms % 22U);
            if (phase < 10U) {
                led_set_palette(slot_color((uint8_t)step), scale);
            } else {
                led_off();
            }
            break;
        }
        case MODE_LONG_STROBE: {
            /* 28 ms ON, 22 ms OFF per slot */
            uint32_t step = now_ms / 50U;
            uint8_t phase = (uint8_t)(now_ms % 50U);
            if (phase < 28U) {
                led_set_palette(slot_color((uint8_t)step), scale);
            } else {
                led_off();
            }
            break;
        }
        case MODE_NANO_STROBE: {
            /* 4 ms ultra-crisp POV dot, 10 ms dark gap */
            uint32_t step = now_ms / 14U;
            uint8_t phase = (uint8_t)(now_ms % 14U);
            if (phase < 4U) {
                led_set_palette(slot_color((uint8_t)step), scale);
            } else {
                led_off();
            }
            break;
        }
        case MODE_TRI_RIBBON: {
            /* Continuous 12 ms per color, no dark gap */
            uint32_t step = now_ms / 12U;
            led_set_palette(slot_color((uint8_t)step), scale);
            break;
        }
        case MODE_STRIBBON: {
            /* Solid color 0 base with fast 6 ms flashes of color 1 and color 2 */
            uint8_t phase = (uint8_t)(now_ms % 42U);
            if (phase < 6U) {
                led_set_palette(c1, scale);
            } else if (phase >= 21U && phase < 27U) {
                led_set_palette(c2, scale);
            } else {
                led_set_palette(c0, (uint8_t)(scale >> 1));
            }
            break;
        }
        case MODE_FANTASY: {
            /* Smooth breathing triangle wave with subtle 8 ms shimmer */
            uint16_t t = (uint16_t)(now_ms % 1200U);
            uint8_t env = (t < 600U) ? (uint8_t)((t * 255UL) / 600U)
                                     : (uint8_t)(((1200U - t) * 255UL) / 600U);
            uint8_t eff = (uint8_t)(((uint16_t)scale * (48U + ((env * 207U) >> 8))) >> 8);
            uint8_t idx = (uint8_t)((now_ms / 1200U) % 3U);
            if ((now_ms % 16U) < 12U) {
                led_set_palette(slot_color(idx), eff);
            } else {
                led_set_palette(slot_color(idx + 1U), (uint8_t)(eff >> 2));
            }
            break;
        }
        case MODE_MORPHING: {
            /* Smooth 1.5 s linear crossfade across the 3 palette slots */
            uint32_t seg = now_ms / 1500U;
            uint16_t frac = (uint16_t)(((now_ms % 1500U) * 255UL) / 1500U);
            uint8_t a = slot_color((uint8_t)seg);
            uint8_t b = slot_color((uint8_t)(seg + 1U));
            uint8_t ra = pgm_read_byte(&COLOR_PALETTE[a].r);
            uint8_t ga = pgm_read_byte(&COLOR_PALETTE[a].g);
            uint8_t ba = pgm_read_byte(&COLOR_PALETTE[a].b);
            uint8_t rb = pgm_read_byte(&COLOR_PALETTE[b].r);
            uint8_t gb = pgm_read_byte(&COLOR_PALETTE[b].g);
            uint8_t bb = pgm_read_byte(&COLOR_PALETTE[b].b);
            uint8_t r = (uint8_t)(((uint16_t)ra * (255U - frac) + (uint16_t)rb * frac) >> 8);
            uint8_t g = (uint8_t)(((uint16_t)ga * (255U - frac) + (uint16_t)gb * frac) >> 8);
            uint8_t bl = (uint8_t)(((uint16_t)ba * (255U - frac) + (uint16_t)bb * frac) >> 8);
            led_set_rgb(r, g, bl, scale);
            break;
        }
        case MODE_SINGLE_RIBBON: {
            /* Solid continuous slot 0 */
            led_set_palette(c0, scale);
            break;
        }
        case MODE_STUTTER_STROBE: {
            /* Double-pulse burst (6 on, 6 off, 6 on, 24 off) per slot */
            uint32_t step = now_ms / 42U;
            uint8_t phase = (uint8_t)(now_ms % 42U);
            if (phase < 6U || (phase >= 12U && phase < 18U)) {
                led_set_palette(slot_color((uint8_t)step), scale);
            } else {
                led_off();
            }
            break;
        }
        default:
            (void)active_slot_count();
            led_off();
            break;
    }
}

/* ---------- Interactive 3-Slot Palette Programming ---------- */
static void run_color_programming(void) {
    flash_feedback(34, 2); /* White double-flash confirms programming mode */

    for (uint8_t slot = 0; slot < 3; slot++) {
        uint8_t pick = cfg.slots[slot];
        while (button_is_down()) {
            delay_ms_busy(10);
        }

        for (;;) {
            /* Show current candidate color (or dim blink if Blank) */
            if (pick == 0) {
                uint8_t blink = ((millis() / 250U) & 1U) ? 20U : 0U;
                led_set_rgb(blink, blink, blink, 255);
            } else {
                led_set_palette(pick, 220);
            }

            if (button_is_down()) {
                uint32_t t0 = millis();
                delay_ms_busy(DEBOUNCE_MS);
                bool picked = false;
                while (button_is_down()) {
                    if ((millis() - t0) >= HOLD_PICK_MS) {
                        cfg.slots[slot] = pick;
                        flash_feedback(34, 1);
                        picked = true;
                        break;
                    }
                }
                if (picked) {
                    break;
                }
                pick = (uint8_t)((pick + 1U) % NUM_COLORS);
            }
        }
    }

    config_save();
    flash_feedback(9, 2); /* Green double-flash confirms palette saved */
}

/* ---------- Main Application Loop ---------- */
int main(void) {
    clock_init();
    gpio_init();
    pwm_init();
    tick_init();
    config_load();
    sei();

    /* Boot straight into Power-Down sleep until first button press */
    bool is_on = false;

    for (;;) {
        if (!is_on) {
            enter_deep_sleep();

            /* Measure wake-up press duration */
            uint32_t t0 = millis();
            delay_ms_busy(DEBOUNCE_MS);
            if (!button_is_down()) {
                continue; /* Spurious glitch */
            }

            bool did_prog = false;
            bool did_bright = false;

            while (button_is_down()) {
                uint32_t held = millis() - t0;
                if (held >= HOLD_LOCK_MS && !did_bright) {
                    did_bright = true;
                    cfg.brightness = (uint8_t)((cfg.brightness + 1U) & 3U);
                    config_save();
                    flash_feedback(13, (uint8_t)(4U - cfg.brightness)); /* Cyan blinks */
                    break;
                } else if (held >= HOLD_PROG_MS && !did_prog) {
                    /* Preview white cue; keep holding to reach brightness, release to program */
                    led_set_palette(34, 140);
                }
            }

            if (did_bright) {
                is_on = true;
                continue;
            }
            if ((millis() - t0) >= HOLD_PROG_MS) {
                run_color_programming();
                is_on = true;
                continue;
            }

            /* Normal short press from OFF -> turn ON */
            is_on = true;
            continue;
        }

        /* Active display loop */
        render_mode(millis());

        if (button_is_down()) {
            uint32_t t0 = millis();
            delay_ms_busy(DEBOUNCE_MS);
            bool turned_off = false;
            bool toggled_lock = false;
            bool did_reset = false;

            while (button_is_down()) {
                uint32_t held = millis() - t0;
                if (held >= HOLD_RESET_MS) {
                    config_defaults();
                    config_save();
                    flash_feedback(1, 3); /* Red 3x = factory reset */
                    did_reset = true;
                    break;
                } else if (held >= HOLD_LOCK_MS && !toggled_lock) {
                    toggled_lock = true;
                    cfg.one_mode_lock ^= 1U;
                    config_save();
                    flash_feedback(34, 2); /* White 2x = 1-mode lock toggled */
                } else if (held >= HOLD_OFF_MS && !turned_off) {
                    turned_off = true;
                    led_off();
                }
            }

            if (did_reset) {
                is_on = true;
            } else if (toggled_lock) {
                is_on = true;
            } else if (turned_off) {
                is_on = false;
            } else {
                /* Short click while ON */
                if (cfg.one_mode_lock) {
                    is_on = false;
                } else {
                    cfg.mode = (uint8_t)((cfg.mode + 1U) % NUM_MODES);
                    config_save();
                }
            }
        }
    }
}
