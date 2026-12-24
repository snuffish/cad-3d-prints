// Flight logic for the Flying Orb 90. No Arduino calls, so it also runs on a PC
// (see ../test_orb_logic.cpp). The orb has one propeller and cannot steer: this
// code only decides when the motor may run and how hard.
#pragma once
#include <math.h>
#include <stdint.h>

namespace orb {

enum State { WAIT, SETTLE, ARMED, FLY, LAND, LOCKED };
enum CutReason { NONE, IMPACT, NO_LIFT, LOW_BATTERY, TIME_UP, LANDED };

struct Config {
  float hoverThrottle = 0.60f;  // set from the bench test: throttle at lift = weight
  float maxThrottle = 0.90f;
  float flySeconds = 8.0f;
  float landSeconds = 8.0f;     // motor off after this even if no floor is seen
  float holdHeight = 1.2f;      // metres above the floor
  float landSpeed = 0.35f;      // metres per second near the floor
  float maxBlind = 0.7f;        // seconds without a height reading before landing
  float blindLift = 0.93f;      // fraction of hover lift when landing blind
  float gain = 2.0f;            // throttle per second for a 1 g lift error
  float minCell = 3.1f;         // volts under load
};

// Accelerations in g. height is in metres; pass a negative value when the sensor
// has no new valid reading.
struct Input { float ax, ay, az; float volts; float height; };

class Logic {
 public:
  explicit Logic(Config c = Config()) : cfg(c) {}
  State state = WAIT;
  CutReason lastCut = NONE;
  float throttle = 0;  // 0..1, already safe to send to the ESC

  void step(const Input& in, float dt) {
    const float mag = sqrtf(in.ax * in.ax + in.ay * in.ay + in.az * in.az);
    timer += dt;
    switch (state) {
      case WAIT: waitForTaps(mag, dt); break;
      case SETTLE: settle(in, mag, dt); break;
      case ARMED: waitForToss(mag, dt); break;
      case FLY:
      case LAND: fly(in, dt); break;
      case LOCKED: if (timer > 2.0f) enter(WAIT); break;
    }
    if (state != FLY && state != LAND) throttle = 0;
  }

 private:
  Config cfg;
  float timer = 0, quiet = 0, freefall = 0, noLift = 0, lowV = 0;
  float sum = 0, count = 0, oneG = 1;
  float fx = 0, fy = 0, fz = 0;
  float h = 0, v = 0, blind = 0, base = 0;
  float first = 0, sinceFirst = 0;
  int readings = 0;
  int taps = 0;
  bool high = false;

  static float clamp(float x, float lo, float hi) { return x < lo ? lo : (x > hi ? hi : x); }

  void enter(State s) {
    state = s;
    timer = quiet = freefall = noLift = lowV = sum = count = 0;
    taps = 0;
    high = false;
  }
  void cut(CutReason r) { throttle = 0; lastCut = r; enter(LOCKED); }

  // Three firm taps within 1.5 s, so a knock on the table cannot arm it.
  void waitForTaps(float mag, float) {
    if (taps && timer > 1.5f) taps = 0;
    if (mag > 2.2f && !high) {
      high = true;
      if (taps == 0) timer = 0;
      if (++taps >= 3) enter(SETTLE);
    } else if (mag < 1.5f) {
      high = false;
    }
  }

  // Hold upright and still for 1 s. This also measures 1 g, sign included.
  void settle(const Input& in, float mag, float dt) {
    if (timer > 5.0f) { enter(WAIT); return; }
    const bool still = fabsf(mag - 1) < 0.15f && fabsf(in.ax) < 0.25f && fabsf(in.ay) < 0.25f;
    if (!still) { quiet = sum = count = 0; return; }
    quiet += dt; sum += in.az; count += 1;
    if (quiet >= 1.0f) { oneG = sum / count; enter(ARMED); }
  }

  // The motor stays off in the hand and starts only in free fall.
  void waitForToss(float mag, float dt) {
    if (timer > 8.0f) { enter(WAIT); return; }
    freefall = mag < 0.35f ? freefall + dt : 0;
    if (freefall >= 0.05f) {
      lastCut = NONE;
      enter(FLY);
      throttle = cfg.hoverThrottle;
      fx = fy = fz = 0;
      base = cfg.hoverThrottle;
      h = v = blind = 0;
      readings = 0;
      sinceFirst = 0;
    }
  }

  void fly(const Input& in, float dt) {
    // An impact is a sudden change. A steady sideways reading is only cage spin.
    const float dx = in.ax - fx, dy = in.ay - fy, dz = in.az - fz;
    const float k = dt / (0.05f + dt);
    fx += k * dx; fy += k * dy; fz += k * dz;
    if (timer > 0.3f || state == LAND)
      if (sqrtf(dx * dx + dy * dy + dz * dz) > 3.0f) { cut(IMPACT); return; }

    lowV = in.volts < cfg.minCell ? lowV + dt : 0;
    if (lowV > 0.3f) { cut(LOW_BATTERY); return; }

    // In the air the accelerometer reads thrust / mass, so 1.0 is hover lift.
    const float lift = fz / oneG;
    if (timer > 0.6f || state == LAND) {
      noLift = lift < 0.3f ? noLift + dt : 0;
      if (noLift > 0.15f) { cut(NO_LIFT); return; }
    }

    // Height estimate: integrate lift, corrected by each height reading.
    v += (lift - 1) * 9.81f * dt;
    h += v * dt;
    blind += dt;
    if (readings) sinceFirst += dt;
    if (in.height >= 0) {
      if (readings == 0) {
        first = h = in.height;
      } else if (readings == 3) {
        // toss speed: slope over the first readings, blind time included
        v = (in.height - first) / sinceFirst;
        h = in.height;
      } else {
        const float e = in.height - h;
        h += 0.35f * e;
        v += 1.5f * e;
      }
      if (readings < 4) ++readings;
      blind = 0;
    }
    const bool canSee = readings > 3 && blind < cfg.maxBlind;
    if (state == LAND && canSee && h < 0.12f) { cut(LANDED); return; }

    float target;
    if (canSee) {
      float vt = state == LAND ? -clamp(0.6f * h, cfg.landSpeed, 0.8f) : clamp(cfg.holdHeight - h, -1.0f, 0.6f);
      target = clamp(1 + 2.5f * (vt - v) / 9.81f, 0.5f, 1.3f);
    } else if (state == FLY && timer < 0.4f) {
      target = 0.8f;  // light lift until the sensor has measured the toss speed
    } else {
      target = state == LAND ? cfg.blindLift : 1.0f;
    }
    // base slowly learns the real hover throttle as the battery sags
    base = clamp(base + cfg.gain * (target - lift) * dt, 0.25f, cfg.maxThrottle);
    throttle = clamp(base * sqrtf(target), 0.2f, cfg.maxThrottle);

    if (state == FLY && (timer > cfg.flySeconds || blind > cfg.maxBlind)) {
      const float t = throttle;
      enter(LAND);
      throttle = t;
    } else if (state == LAND && timer > cfg.landSeconds) {
      cut(TIME_UP);
    }
  }
};

}  // namespace orb
