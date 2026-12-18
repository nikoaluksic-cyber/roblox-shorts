# drive-in at the origin: the screen faces +Z (opening x -16..16, y 1..21, front face z -29);
# behind it a jungle set (the "movie") from z -31 to -70. Cars face the screen (-Z).
SCR_Z = -29.0          # front face of the screen frame
OPEN_W, OPEN_Y0, OPEN_Y1 = 32.0, 1.0, 21.0
JUNGLE_Y = 1.0         # jungle floor top
SHACK = (24.0, -18.0)  # snack shack (giant popcorn bucket on the roof)
CARS = [(-24.0, -8.0), (-14.0, -8.0), (14.0, -8.0), (24.0, -8.0), (-24.0, 4.0), (-14.0, 4.0), (14.0, 4.0), (24.0, 4.0)]
HOOD_Y = 2.2           # car hood top
RULE = (-24.0, 13.0)   # rule board
STREET = (300.0, 0.0)  # Main Street along X; the mall on the north side at x +30
MALL_DX = 30.0
MALL_TOP = 16.0
REX_S = 0.9
