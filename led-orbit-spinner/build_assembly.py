from build123d import *

disc = import_step("/Users/snuffish/.gemini/antigravity/scratch/led-orbit-spinner-remake/disc_remake.step")
disc.label = "Spinner_Disc_Remake"
disc.color = Color(0.75, 0.14, 0.16)

cover = import_step("/Users/snuffish/.gemini/antigravity/scratch/led-orbit-spinner-remake/cover_remake.step")
cover = cover.move(Location((0, 0, 6.2)))
cover.label = "Spinner_Cover_Remake"
cover.color = Color(0.95, 0.93, 0.88)

part = Compound(children=[disc, cover])
