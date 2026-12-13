"""Layout for 'you pay with jokes'.  One shopping street; every shop faces +Z, cameras sit south (+Z) looking north.
Looking toward -Z, screen-right is +X.  Characters facing the camera use yaw ~180."""
PIZZA = 0.0        # pizza walk-up window (counter at z -3, cashier behind it)
CARS = 60.0        # car lot
BAKERY = 120.0     # bakery with the giant cake on an outdoor table
COUNTER_X0, COUNTER_X1, COUNTER_Z = -4.0, 1.0, -3.0
CASHIER = (-1.5, -4.8)
CUSTOMER = (2.3, -1.0)
TABLE = (BAKERY + 1.0, -1.0)
