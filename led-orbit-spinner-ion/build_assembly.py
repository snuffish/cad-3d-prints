import os
from build123d import *

# Combined 2-part B-Rep assembly: GloFX 3-LED Ion Orbit (Scaled Ø143.25 mm)
# Bottom Shell (Z = 0..5.80) + Top Shell flipped 180° around Y and seated flush at Z = 5.80..11.60 mm.
TOTAL_H = 11.60
HERE = os.path.dirname(os.path.abspath(__file__))

bottom = import_step(os.path.join(HERE, "shell_bottom_ion.step"))
bottom.label = "IonOrbit_Shell_Bottom_143mm"
bottom.color = Color(0.82, 0.90, 0.96)

top = import_step(os.path.join(HERE, "shell_top_ion.step"))
top = top.move(Pos(0, 0, TOTAL_H) * Rot(0, 180, 0))
top.label = "IonOrbit_Shell_Top_143mm"
top.color = Color(0.90, 0.95, 0.99)

part = Compound(children=[bottom, top])
