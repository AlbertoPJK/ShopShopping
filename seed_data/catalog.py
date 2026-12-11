"""
Departments and stores for the seed data.

Each store has a pricing "personality" that seed.py uses to decide
which products it stocks and what it charges for them.
"""

from collections import namedtuple

DEPARTMENTS = [
    (1, "Produce"),
    (2, "Butcher"),
    (3, "Grains"),
    (4, "Dairy"),
    (5, "Pantry"),
    (6, "Frozen"),
    (7, "Toppings and Sauces"),
    (8, "Spices and Seasonings"),
    (9, "Baking"),
    (10, "International"),
    (11, "Beverages"),
    (12, "Snacks and Sweets"),
]

ALL = "all"

# price_factor  multiplies a product's typical price (1.00 = typical).
# coverage      chance the store stocks any everyday product.
# focus         departments the store stocks almost completely.
# specialty     departments whose specialty items the store carries
#               (specialty items are never found anywhere else).
StoreProfile = namedtuple("StoreProfile", "id name price_factor coverage focus specialty")

STORE_PROFILES = [
    #            id  name                      price  cover  focus              specialty
    StoreProfile(1,  "Trader Joe's",           0.92,  0.40,  (6, 12),           (6, 12)),
    StoreProfile(2,  "Whole Foods",            1.28,  0.70,  (1, 2, 4),         ALL),
    StoreProfile(3,  "Kroger's",               0.98,  0.85,  (),                ()),
    StoreProfile(4,  "Lucky's",                1.04,  0.60,  (),                ()),
    StoreProfile(5,  "Safeway",                1.15,  0.80,  (),                ()),
    StoreProfile(6,  "Walmart",                0.86,  0.75,  (),                ()),
    StoreProfile(7,  "Aldi",                   0.78,  0.30,  (1, 4),            ()),
    StoreProfile(8,  "Costco",                 0.80,  0.22,  (2,),              (2,)),
    StoreProfile(9,  "Sprouts Farmers Market", 1.08,  0.50,  (1, 8),            (1, 3, 5, 8, 9)),
    StoreProfile(10, "H Mart",                 0.94,  0.35,  (10,),             (1, 8, 10)),
]
