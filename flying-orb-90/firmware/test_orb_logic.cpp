// Runs the flight logic on a PC:  g++ -std=c++17 -Wall -Wextra -o /tmp/t test_orb_logic.cpp && /tmp/t
#include <cstdio>
#include <cstdlib>
#include <initializer_list>
#include "flying_orb/orb_logic.h"
using namespace orb;

static const float DT = 0.004f;
static int checks = 0;
#define CHECK(c) do { ++checks; if (!(c)) { printf("FAIL line %d: %s\n", __LINE__, #c); exit(1); } } while (0)

static void run(Logic& l, float s, float az, float ax = 0, float v = 3.8f) {
  for (float t = 0; t < s; t += DT) l.step({ax, 0, az, v, -1}, DT);
}
static void taps(Logic& l, int n) { for (int i = 0; i < n; i++) { run(l, 0.02f, 3); run(l, 0.2f, 1); } }
static void arm(Logic& l, float g = 1) { taps(l, 3); run(l, 1.1f, g); }
static void toss(Logic& l) { run(l, 0.08f, 0.05f); }

// Simple vertical flight: lift follows throttle with a 60 ms motor lag.
struct Sim { float lift = 0, v = 1.0f, h = 1.5f, top = 1.5f, low = 9; int n = 0; };
static void fly(Logic& l, Sim& s, float seconds, float hover, float g = 1, bool sensor = true) {
  for (float t = 0; t < seconds && (l.state == FLY || l.state == LAND); t += DT) {
    const float want = (l.throttle / hover) * (l.throttle / hover);
    s.lift += (want - s.lift) * DT / 0.06f;
    s.v += ((s.lift - 1) * 9.81f - 0.4f * s.v) * DT;
    s.h += s.v * DT;
    if (s.h > s.top) s.top = s.h;
    if (s.h < s.low) s.low = s.h;
    // a reading every 36 ms, up to 3 m, with 1 cm of alternating error
    const bool fresh = sensor && ++s.n % 9 == 0 && s.h < 3;
    const float seen = fresh ? s.h + (s.n % 2 ? 0.01f : -0.01f) : -1;
    l.step({2.0f, 0, s.lift * g, 3.7f, seen}, DT);  // 2 g steady sideways = cage spin
  }
}

int main() {
  { Logic l; taps(l, 2); run(l, 3, 1); CHECK(l.state == WAIT); }              // two taps do not arm
  { Logic l; run(l, 0.2f, 0); CHECK(l.state == WAIT && l.throttle == 0); }    // dropping it unarmed
  { Logic l; arm(l); CHECK(l.state == ARMED && l.throttle == 0); }            // off while held
  { Logic l; arm(l); run(l, 9, 1); CHECK(l.state == WAIT); }                  // arming times out
  { Logic l; taps(l, 3); run(l, 6, 0.6f, 0.8f); CHECK(l.state == WAIT); }     // tilted: refuses
  { Logic l; arm(l); toss(l); CHECK(l.state == FLY && l.throttle > 0.3f); }
  { Logic l; arm(l, -1); toss(l); CHECK(l.state == FLY); Sim s; fly(l, s, 2, 0.6f, -1); CHECK(l.state == FLY); }  // board upside down
  { Logic l; arm(l); toss(l); Sim s; fly(l, s, 2, 0.6f); l.step({6, 0, 1, 3.7f, -1}, DT);
    CHECK(l.state == LOCKED && l.lastCut == IMPACT && l.throttle == 0); }
  { Logic l; arm(l); toss(l); run(l, 1.5f, 0); CHECK(l.state != FLY && l.lastCut == NO_LIFT); }
  { Logic l; arm(l); toss(l); run(l, 0.6f, 1, 0, 2.9f); CHECK(l.lastCut == LOW_BATTERY); }
  // configured hover throttle is 0.60: 10 % off must hold height, 25 % off must still land
  for (float hover : {0.45f, 0.54f, 0.60f, 0.66f, 0.75f}) for (float v0 : {-1.0f, 0.5f, 2.0f}) {
    Logic l; arm(l); toss(l); Sim s; s.v = v0; fly(l, s, 6, hover);
    const float held = s.h;
    fly(l, s, 20, hover);
    printf("hover throttle %.2f, toss %+.1f m/s: peak %.2f m, held %.2f m, cut at %.2f m and %.2f m/s, reason %d\n",
           hover, v0, s.top, held, s.h, s.v, l.lastCut);
    CHECK(l.lastCut == LANDED && s.h < 0.25f && fabsf(s.v) < 0.8f);
    if (fabsf(hover - 0.6f) < 0.07f) CHECK(s.top < 2.5f && fabsf(held - 1.2f) < 0.25f);
  }
  { Logic l; arm(l); toss(l); Sim s; float t = 0; while (l.state == FLY || l.state == LAND) { fly(l, s, 0.1f, 0.6f, 1, false); t += 0.1f; }
    printf("height sensor dead: motor off after %.1f s, peak %.1f m\n", t, s.top); CHECK(t < 9.2f); }
  printf("%d checks passed\n", checks);
}
