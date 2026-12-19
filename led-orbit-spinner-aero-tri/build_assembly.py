import os
from build123d import *

# Combined 2-part B-Rep assembly: Monocoque Aero-Tri Disc + Flush Monocoque Cover (Option 2 Smoked Translucent)
# Both halves integrate seamless 0.60 mm flush translucent diffusers directly over all 4 LEDs (zero separate lenses).
RIM_H = 7.4
HERE = os.path.dirname(os.path.abspath(__file__))

disc = import_step(os.path.join(HERE, "disc_aero_tri.step"))
disc.label = "AeroTri_Disc_143mm"
disc.color = Color(0.24, 0.27, 0.32)

cover = import_step(os.path.join(HERE, "cover_aero_tri.step"))
cover = cover.move(Location((0, 0, RIM_H)))
cover.label = "AeroTri_Cover_Monocoque_143mm"
cover.color = Color(0.32, 0.36, 0.42)

part = Compound(children=[disc, cover])
