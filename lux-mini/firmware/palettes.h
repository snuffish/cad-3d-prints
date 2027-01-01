#ifndef LUX_PALETTES_H
#define LUX_PALETTES_H

#include <stdint.h>
#include <avr/pgmspace.h>

/*
 * 34 vibrant colors + Blank (index 0), matching the GloFX Lux 2.0 35-color palette.
 * Values are perceptual 8-bit RGB (0..255) mapped through a 25 kHz gamma LUT at runtime.
 */
#define NUM_COLORS 35

typedef struct {
    uint8_t r;
    uint8_t g;
    uint8_t b;
} rgb_t;

static const rgb_t COLOR_PALETTE[NUM_COLORS] PROGMEM = {
    {   0,   0,   0 }, /*  0: Blank (Off)         */
    { 255,   0,   0 }, /*  1: Red                 */
    { 255,  32,   0 }, /*  2: Red-Orange          */
    { 255,  80,   0 }, /*  3: Orange              */
    { 255, 140,   0 }, /*  4: Amber               */
    { 255, 200,   0 }, /*  5: Gold                */
    { 255, 255,   0 }, /*  6: Yellow              */
    { 180, 255,   0 }, /*  7: Lime                */
    {  90, 255,   0 }, /*  8: Chartreuse          */
    {   0, 255,   0 }, /*  9: Green               */
    {   0, 255,  60 }, /* 10: Emerald             */
    {   0, 255, 130 }, /* 11: Mint                */
    {   0, 255, 200 }, /* 12: Seafoam             */
    {   0, 255, 255 }, /* 13: Cyan / Aqua         */
    {   0, 190, 255 }, /* 14: Sky Blue            */
    {   0, 110, 255 }, /* 15: Ice Blue            */
    {   0,  40, 255 }, /* 16: Royal Blue          */
    {   0,   0, 255 }, /* 17: Blue                */
    {  60,   0, 255 }, /* 18: Indigo              */
    { 120,   0, 255 }, /* 19: Violet              */
    { 180,   0, 255 }, /* 20: Purple              */
    { 255,   0, 255 }, /* 21: Magenta             */
    { 255,   0, 170 }, /* 22: Hot Pink            */
    { 255,   0,  90 }, /* 23: Rose                */
    { 255,   0,  35 }, /* 24: Crimson             */
    { 255, 110, 110 }, /* 25: Salmon / Coral      */
    { 255, 160, 120 }, /* 26: Peach               */
    { 255, 230, 140 }, /* 27: Warm Yellow         */
    { 160, 255, 160 }, /* 28: Pastel Green        */
    { 140, 255, 230 }, /* 29: Pastel Aqua         */
    { 130, 190, 255 }, /* 30: Periwinkle          */
    { 190, 130, 255 }, /* 31: Lavender            */
    { 255, 130, 210 }, /* 32: Bubblegum Pink      */
    { 255, 230, 200 }, /* 33: Warm White          */
    { 255, 255, 255 }, /* 34: Pure White          */
};

/*
 * 64-entry gamma (gamma ~= 2.2) lookup table scaling 6-bit input (0..63) -> 0..399
 * for TCA0 25 kHz hardware PWM (F_CPU = 10 MHz, PER = 399).
 */
#define PWM_TOP 399U

static const uint16_t GAMMA6_TO_PWM[64] PROGMEM = {
      0,   0,   1,   1,   2,   2,   3,   4,
      5,   6,   8,   9,  11,  13,  15,  17,
     20,  23,  26,  29,  32,  36,  40,  44,
     48,  53,  57,  62,  68,  73,  79,  85,
     91,  98, 105, 112, 120, 128, 136, 144,
    153, 162, 171, 181, 191, 201, 212, 223,
    234, 246, 258, 270, 283, 296, 310, 323,
    338, 352, 367, 383, 399, 399, 399, 399
};

#endif /* LUX_PALETTES_H */
