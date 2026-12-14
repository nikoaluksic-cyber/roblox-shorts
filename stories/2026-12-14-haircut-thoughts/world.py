"""Layout for 'the barber cuts your hair into whatever you think about'.
Interior barbershop at x=0 (open to +Z, cameras south looking north -Z).  Street/exterior of the shop at x=STREET.
yaw 0 faces -Z, 180 faces +Z (camera), -90 faces +X, 90 faces -X."""
SHOP = 0.0
CHAIRS = (-7.0, 0.0, 7.0)      # barber chairs (x), all at z = CHAIR_Z, facing +Z
CHAIR_Z = -4.0
SEAT = 2.0                     # seat top height: a seated character's root y
CEIL = 12.0
STREET = 200.0                 # exterior: the shop facade (front face at z = -2)
FRONT = -2.0
