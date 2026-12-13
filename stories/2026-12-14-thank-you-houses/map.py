import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from world import *

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=14)
CAMS = cam_spots(HERE)
ground()

# ------------------------------------------------------------------ street
road(-220, 0, 220, 0, w=STREET_HALF * 2)
for z in (WALK_N, WALK_S):
    sidewalk(-220, z, 220, z, w=5)
for x in range(-150, 151, 30):
    if abs(x - MAILBOX[0]) > 8:          # keep the ZIP CODE sign clear
        lamp(x, WALK_N - 2.2)
    lamp(x + 15, WALK_S + 2.2)
# driveway lines & mailboxes along the street
def mailbox(x, z, c=(40, 90, 190)):
    vcyl(x, 0, z, 3.2, 0.25, (90, 60, 40), "Wood")
    block((x, 3.5, z), (0.9, 0.8, 1.4), c, "Metal")


# ------------------------------------------------------------------ the neighbour's house that pops (scale group)
group_parts("pop", house, POP[0], POP[1], 16, 14, 10, (200, 225, 240), (70, 95, 150), 0)
GROUPS["pop"] = {"type": "scale", "base": list(POP_BASE), "track": [[t, k] for t, k in POP_GROW]}
mailbox(POP[0] + 6, WALK_N + 2.8)

# ------------------------------------------------------------------ Grandma Rose's mansion
mx, mz, mw, md, mh = MANSION
house(mx, mz, mw, md, mh, (250, 235, 240), (150, 60, 90), 0)
for sx in (-1, 1):  # wings
    house(mx + sx * (mw / 2 + 9), mz + 3, 16, 20, 15, (250, 235, 240), (150, 60, 90), 0)
fz = mz + md / 2
for i in range(6):  # front columns
    vcyl(mx - 15 + i * 6, 0, fz + 3.5, mh * 0.8, 1.4, (255, 255, 255), "Marble")
block((mx, mh * 0.8 + 0.5, fz + 3.5), (34, 1.2, 4.5), (255, 255, 255), "Marble")
for row in (0.3, 0.68):  # rows of windows
    for i in range(7):
        x = mx - 18 + i * 6
        if abs(x - mx) < 3:
            continue
        block((x, mh * row, fz + 0.05), (2.6, 3.4, 0.2), WHITE)
        block((x, mh * row, fz + 0.12), (2.1, 2.9, 0.15), (255, 225, 140), "Neon")
for i in range(8):  # hedge + roses
    bush(mx - 21 + i * 6, fz + 7, 0.9)
    flowers(mx - 21 + i * 6, fz + 8.5, 3)

# ------------------------------------------------------------------ the mailman's enormous house + giant mailbox
ax, az, aw, ad, ah = MAIL
house(ax, az, aw, ad, ah, (235, 210, 170), (60, 80, 150), 0)
afz = az + ad / 2
for row in (0.25, 0.5, 0.75):
    for i in range(6):
        x = ax - 20 + i * 8
        if abs(x - ax) < 4 and row < 0.3:
            continue
        block((x, ah * row, afz + 0.05), (3.4, 4.2, 0.2), WHITE)
        block((x, ah * row, afz + 0.12), (2.8, 3.6, 0.15), (150, 200, 235), "Glass")
bx_, bz_ = MAILBOX
vcyl(bx_, 0, bz_, 9, 1.0, (90, 60, 40), "Wood")
block((bx_, 6.2, bz_ + 0.7), (0.6, 0.6, 0.5), (90, 60, 40), "Wood")   # bracket holding the sign
block((bx_, 11.0, bz_), (4.5, 4.0, 7.0), (40, 90, 190), "Metal")
part("Cylinder", (bx_, 13.0, bz_), (7.0, 4.5, 4.5), (40, 90, 190), "Metal", (0, 90, 0))
block((bx_ + 2.6, 13.5, bz_ - 1.0), (0.3, 3.5, 0.6), (220, 40, 40), "Metal")
block((bx_ + 2.6, 15.0, bz_ - 2.0), (0.3, 1.2, 2.0), (220, 40, 40), "Metal")
sign((bx_, 6.2, bz_ + 1.05), (5.5, 1.6, 0.25), "ZIP CODE 00001", (30, 50, 120), (250, 245, 230), yaw=180)

# ------------------------------------------------------------------ Leo's shed (scale group, grows backwards from its front wall)
def shed():
    x, z = SHED
    w, d, h = SHED_W, SHED_D, SHED_H
    parts = [("Block", (0, h / 2, 0), (w, h, d), (175, 125, 80), "WoodPlanks", (0, 0, 0)),
             ("Block", (0, h + 0.55, -0.1), (w + 0.8, 0.3, d + 1.0), (110, 70, 45), "Wood", (-12, 0, 0)),
             ("Block", (0, h * 0.42, d / 2 + 0.05), (1.5, h * 0.8, 0.12), (110, 70, 40), "Wood", (0, 0, 0)),
             ("Block", (0.5, h * 0.42, d / 2 + 0.12), (0.12, 0.12, 0.1), (230, 190, 60), "Metal", (0, 0, 0)),
             ("Block", (w * 0.3, h * 0.66, d / 2 + 0.04), (1.0, 0.9, 0.1), WHITE, "SmoothPlastic", (0, 0, 0)),
             ("Block", (w * 0.3, h * 0.66, d / 2 + 0.1), (0.8, 0.7, 0.1), (255, 225, 140), "Neon", (0, 0, 0))]
    place(parts, x, 0, z, 180)


group_parts("shed", shed)
GROUPS["shed"] = {"type": "scale", "base": [SHED[0], 0.0, SHED_FRONT], "track": [[round(t, 3), round(shed_k(t), 4)] for t in
                  [0, 23.75] + [23.75 + i * (26.4 - 23.75) / 40 for i in range(41)] + [60]]}
block((SHED[0], 0.1, SHED_FRONT - 0.9), (1.6, 0.2, 1.6), (150, 150, 150), "Concrete")   # static step (no mailbox: the crowd stands here)

# ------------------------------------------------------------------ cat tree (cat sits on a branch, ladder leans on it)
cx, cz = CAT_TREE
plain_tree(cx, cz, 1.25)
block((LADDER_X - 1.7, 6.5, LADDER_Z0 + 3.6), (0.7, 0.7, 6.0), BARK, "Wood")             # branch reaches out past the leaves
TAN = 0.1405                                                                    # tan(8 deg)
for rx in (LADDER_X - 1.7, LADDER_X + 1.7):
    block((rx, 3.1, LADDER_Z0 + 3.1 * TAN), (0.25, 6.2, 0.25), WOOD, "Wood", (-8, 0, 0))
for i in range(6):
    y = 0.6 + i * 1.0
    block((LADDER_X, y, LADDER_Z0 + y * TAN), (3.4, 0.18, 0.18), PLANK, "Wood")

# ------------------------------------------------------------------ the mayor's bike (along X, wheels spin around Z)
bx, bz = BIKE
for wx in (bx - 1.6, bx + 1.6):
    part("Cylinder", (wx, 1.1, bz), (0.3, 2.2, 2.2), (30, 30, 30), "SmoothPlastic", (0, 90, 0))
    part("Cylinder", (wx, 1.1, bz), (0.34, 0.7, 0.7), (200, 200, 205), "Metal", (0, 90, 0))
block((bx, 1.7, bz), (3.0, 0.25, 0.25), (210, 40, 40), "Metal", (0, 0, -12))
block((bx - 0.6, 2.0, bz), (0.25, 1.6, 0.25), (210, 40, 40), "Metal", (0, 0, 15))
block((bx + 1.3, 2.1, bz), (0.25, 1.9, 0.25), (210, 40, 40), "Metal", (0, 0, -15))
block((bx - 0.8, 2.85, bz), (1.0, 0.25, 0.6), (30, 30, 30), "SmoothPlastic")
block((bx + 1.55, 3.05, bz), (0.2, 0.2, 1.6), (180, 180, 185), "Metal")
block((bx + 1.6, 0.15, bz + 0.6), (0.9, 0.3, 0.5), (200, 30, 30), "Metal")   # toolbox

# ------------------------------------------------------------------ the rest of the street
keep = [(POP[0], POP[1], 14), (mx, mz, 50), (ax, az, 34), (SHED[0], SHED[1] + 20, 38), (cx, cz, 6), (bx, bz, 4),
        (GROCERY_HOUSE[0], GROCERY_HOUSE[1], 10), (bx_, bz_, 5)]
north_x = [x for x in range(-200, 201, 24) if all(abs(x - k) > 14 for k in (POP[0],)) and not (-90 < x < -28) and not (45 < x < 110)]
for x in north_x:
    house(x, -28, random.uniform(15, 18), 14, random.uniform(9, 11), yaw=0)
    mailbox(x + 6, WALK_N + 2.8, random.choice([(40, 90, 190), (200, 60, 50), (60, 140, 70)]))
south_x = [x for x in range(-200, 201, 24) if abs(x - SHED[0]) > 40]
for x in south_x:
    house(x, 28, random.uniform(15, 18), 14, random.uniform(9, 11), yaw=180)
    mailbox(x - 6, WALK_S - 2.8, random.choice([(40, 90, 190), (200, 60, 50), (60, 140, 70)]))
house(GROCERY_HOUSE[0], GROCERY_HOUSE[1], 16, 14, 10, (250, 200, 190), (185, 60, 50), 180)
# back gardens: trees behind the house rows
scatter(40, 45, 190, 4, lambda x, z: plain_tree(x, z, random.uniform(0.9, 1.5)),
        keep=keep + [(x, -28, 12) for x in range(-220, 221, 12)] + [(x, 28, 12) for x in range(-220, 221, 12)] +
        [(x, 0, 16) for x in range(-220, 221, 10)], cams=CAMS)
for x in range(-140, 141, 36):  # street trees on the grass strips
    if all(math.hypot(x - kx, 15 - kz) > kr + 4 for kx, kz, kr in keep) and abs(x - SHED[0]) > 16:
        plain_tree(x + 7, 15.5, 0.8)
tree_ring()
sky_clouds(40)
save(__file__)
