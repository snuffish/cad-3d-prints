// Flying Orb 90 firmware for the Seeed Studio XIAO nRF52840 Sense.
// Board package: "Seeed nRF52 mbed-enabled Boards".
// Libraries: "Seeed Arduino LSM6DS3" and "VL53L1X" by Pololu.
//
// Bench test over USB serial (115200 baud), orb clamped to a scale:
//   t 40   run the motor at 40 % for 3 seconds
//   x      stop now
#include <LSM6DS3.h>
#include <Servo.h>
#include <VL53L1X.h>
#include <Wire.h>
#include "orb_logic.h"

const int ESC_PIN = D2;
const int ESC_MIN_US = 1000, ESC_MAX_US = 2000;

LSM6DS3 imu(I2C_MODE, 0x6A);
Servo esc;
VL53L1X tof;  // SDA to D4, SCL to D5
orb::Logic logic;
uint32_t lastUs, benchUntil = 0;
float benchThrottle = 0;
orb::State lastState = orb::WAIT;

void led(bool r, bool g, bool b) {  // on-board LED is active low
  digitalWrite(LEDR, !r); digitalWrite(LEDG, !g); digitalWrite(LEDB, !b);
}

float cellVolts() {
  return analogRead(P0_31) * (3.3f / 4096.0f) * (1510.0f / 510.0f);
}

void setThrottle(float t) {
  esc.writeMicroseconds(t <= 0 ? ESC_MIN_US : ESC_MIN_US + (int)(t * (ESC_MAX_US - ESC_MIN_US)));
}

void setup() {
  esc.attach(ESC_PIN);
  setThrottle(0);
  pinMode(LEDR, OUTPUT); pinMode(LEDG, OUTPUT); pinMode(LEDB, OUTPUT);
  pinMode(P0_14, OUTPUT);
  digitalWrite(P0_14, LOW);  // keep low: enables the battery divider and protects P0.31
  analogReadResolution(12);
  Serial.begin(115200);
  imu.settings.accelRange = 16;
  imu.settings.accelSampleRate = 416;
  while (imu.begin() != 0) { led(true, false, false); delay(200); led(false, false, false); delay(200); }
  Wire.begin();
  Wire.setClock(400000);
  tof.setTimeout(100);
  while (!tof.init()) { led(true, false, true); delay(200); led(false, false, false); delay(200); }
  tof.setDistanceMode(VL53L1X::Long);
  tof.setMeasurementTimingBudget(33000);
  tof.startContinuous(35);
  delay(3000);  // ESC start-up tones, throttle held at zero
  lastUs = micros();
}

// Metres from the sensor to the floor, or -1 when there is no new valid reading.
float floorHeight() {
  if (!tof.dataReady()) return -1;
  const uint16_t mm = tof.read(false);
  return tof.ranging_data.range_status == VL53L1X::RangeValid ? mm * 0.001f : -1;
}

void readSerial() {
  if (!Serial.available()) return;
  const char c = Serial.read();
  if (c == 'x') benchUntil = 0;
  if (c == 't' && logic.state == orb::WAIT) {
    benchThrottle = constrain(Serial.parseInt(), 0L, 100L) / 100.0f;
    benchUntil = millis() + 3000;
  }
}

void loop() {
  const uint32_t now = micros();
  if (now - lastUs < 4000) return;  // 250 Hz
  const float dt = (now - lastUs) * 1e-6f;
  lastUs = now;

  readSerial();
  if (benchUntil) {
    if ((int32_t)(benchUntil - millis()) > 0) {
      setThrottle(benchThrottle);
      Serial.print("cell V "); Serial.println(cellVolts());
      return;
    }
    benchUntil = 0;
    setThrottle(0);
  }

  orb::Input in{imu.readFloatAccelX(), imu.readFloatAccelY(), imu.readFloatAccelZ(), cellVolts(), floorHeight()};
  logic.step(in, dt);
  setThrottle(logic.throttle);

  if (logic.state != lastState) {
    lastState = logic.state;
    if (lastState == orb::LOCKED) { Serial.print("motor cut, reason "); Serial.println((int)logic.lastCut); }
  }
  const bool blink = (millis() / 150) % 2;
  switch (logic.state) {
    case orb::WAIT:   led(false, false, (millis() / 1000) % 2); break;  // slow blue
    case orb::SETTLE: led(true, true, false); break;                    // yellow
    case orb::ARMED:  led(false, blink, false); break;                  // fast green
    case orb::LOCKED: led(true, false, false); break;                   // red
    default:          led(true, true, true); break;                     // white
  }
}
