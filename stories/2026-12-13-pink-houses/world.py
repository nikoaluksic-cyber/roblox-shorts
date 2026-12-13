"""Layout for 'every house must be pink'.  One street; houses/shops face +Z, cameras sit south (+Z) looking north.
Looking toward -Z, screen-right is +X.  Characters facing the camera use yaw ~180."""
LEO = 0.0          # Leo's house (front wall at z -6)
ROSA = 26.0        # Rosa's house next door
STORE = 80.0       # paint store
BAKERY, SCHOOL, POLICE = -70.0, -110.0, -150.0
HZ = -13.0         # house centre z (depth 14 -> front wall z -6)
PINK, PINK2, ROOF = (255, 150, 195), (245, 120, 175), (200, 70, 120)
BLUE, BLUE_ROOF = (60, 120, 235), (30, 60, 150)
ROOF2 = (235, 95, 150)
