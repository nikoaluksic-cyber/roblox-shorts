"""Layout for 'chalk drawings come to life'.  Cameras mostly south (+Z) looking north.
Blacktop x -36..36, z -52..14 (top y 0.12).  Sidewalk z 15..20, road z 21..31.  Fence z -53, school z -75.
Robot base (RX, RZ) faces +Z.  Unicorn base (UX, UZ), body along X, head at +X."""
TOP = 0.12
RX, RZ = 0.0, -8.0
UX, UZ, US = -14.0, -12.0, 0.9
TRUCK = (-4.0, 6.5)        # centre; length along X 10, width 5
BUS = (10.5, -8.0)         # centre; length along Z 12, width 4.6
AVA = (22.0, 6.0)
MAXP = (31.2, -2.0)
BOARD = (28.0, -2.5)
RIDE_DX = -10.0
LEO = (-16.0, 0.0)
RUBY = (-26.0, 2.5)
ERASER = (-26.0, -8.0)     # centre at pop; 16 long (X) x 7 tall x 9 deep
ERASE_DX = 12.0             # slides +X until its right edge touches the robot's right foot
SIGN = (18.0, -52.6)
PRINC = (12.4, -50.4)
