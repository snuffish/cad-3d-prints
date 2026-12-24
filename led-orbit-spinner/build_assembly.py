import os

from build123d import *

HERE = os.path.dirname(os.path.abspath(__file__))

disc = import_step(os.path.join(HERE, "disc_remake.step"))
disc.label = "Spinner_Disc_Remake"
disc.color = Color(0.75, 0.14, 0.16)

cover = import_step(os.path.join(HERE, "cover_remake.step"))
cover = cover.move(Location((0, 0, 6.2)))
cover.label = "Spinner_Cover_Remake"
cover.color = Color(0.95, 0.93, 0.88)

part = Compound(children=[disc, cover])
