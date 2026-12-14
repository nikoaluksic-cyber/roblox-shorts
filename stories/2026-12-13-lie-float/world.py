"""Layout for 'you can't feed the ducks'.  Every set faces +Z; cameras sit south (+Z) looking north (-Z).
Looking toward -Z, screen-right is +X.  Characters facing the camera use yaw ~180."""
PARK = 0.0           # duck pond (centre x 0, z -10)
POND = (0.0, -10.0, 24.0, 12.0)      # cx, cz, width (x), depth (z)  -> water x -12..12, z -16..-4
SCHOOL = 100.0
FIELD = 190.0
BATH = 290.0         # bathroom interior (open towards +Z)
FLOCK0 = (0.0, 400.0)                # where the following flock is built (moved into place by its track)
FISH0 = (0.0, 440.0)
WATER = (70, 160, 230)
