"""
Code to fill the database with sample data.
Run once on an empty database: python seed.py
"""

from models import Department, Product, Store, Recipe, InRecipe, ProductStore

DEPARTMENTS = [
    Department(id=1, name="Produce"),
    Department(id=2, name="Butcher"),
    Department(id=3, name="Grains"),
    Department(id=4, name="Dairy"),
    Department(id=5, name="Pantry"),
    Department(id=6, name="Frozen"),
    Department(id=7, name="Toppings and Sauces"),
]

PRODUCTS = [
    Product(id=1, name="Apple", department_id=1),
    Product(id=2, name="Bunch of Bananas", department_id=1),
    Product(id=3, name="Head of Lettuce", department_id=1),
    Product(id=4, name="Pork Sausage", department_id=2),
    Product(id=5, name="Beef Patties", department_id=2),
    Product(id=6, name="Smoked Salmon", department_id=2),
    Product(id=7, name="Whole Grain Bread", department_id=3),
    Product(id=8, name="Hamburger Bun", department_id=3),
    Product(id=9, name="Bagel", department_id=3),
    Product(id=10, name="Whole Milk", department_id=4),
    Product(id=11, name="Gouda Cheese", department_id=4),
    Product(id=12, name="Large Eggs", department_id=4),
    Product(id=13, name="Cream Cheese", department_id=4),
    Product(id=14, name="Peanut Butter", department_id=5),
    Product(id=15, name="Raspberry Preserves", department_id=5),
    Product(id=16, name="Crackers", department_id=3),
    Product(id=17, name="Fusilli Pasta", department_id=3),
    Product(id=18, name="Mixed Seafood", department_id=6),
    Product(id=19, name="Frozen Pizza", department_id=6),
    Product(id=20, name="Vanilla Ice Cream", department_id=6),
    Product(id=21, name="Basil Pesto", department_id=7),
    Product(id=22, name="Ketchup", department_id=7),
    Product(id=23, name="Mayonnaise", department_id=7),
]

STORES = [
    Store(id=1, name="Trader Joe's"),
    Store(id=2, name="Whole Foods"),
    Store(id=3, name="Kroger's"),
    Store(id=4, name="Lucky's"),
]

RECIPES = [

]

INRECIPES = [

]

PRODUCTSTORES = [
    # Apple
    ProductStore(store_id=1, product_id=1, price=0.84, stock=40),
    ProductStore(store_id=2, product_id=1, price=1.19, stock=53),
    ProductStore(store_id=3, product_id=1, price=1.15, stock=66),
    ProductStore(store_id=4, product_id=1, price=0.90, stock=79),
    # Bunch of Bananas
    ProductStore(store_id=1, product_id=2, price=1.53, stock=47),
    ProductStore(store_id=2, product_id=2, price=1.50, stock=60),
    ProductStore(store_id=4, product_id=2, price=1.65, stock=86),
    # Head of Lettuce
    ProductStore(store_id=1, product_id=3, price=2.34, stock=54),
    ProductStore(store_id=2, product_id=3, price=1.65, stock=67),
    ProductStore(store_id=3, product_id=3, price=1.58, stock=80),
    # Pork Sausage
    ProductStore(store_id=1, product_id=4, price=7.18, stock=61),
    ProductStore(store_id=3, product_id=4, price=5.97, stock=87),
    ProductStore(store_id=4, product_id=4, price=6.96, stock=20),
    # Beef Patties
    ProductStore(store_id=1, product_id=5, price=5.85, stock=68),
    ProductStore(store_id=2, product_id=5, price=7.51, stock=81),
    ProductStore(store_id=4, product_id=5, price=8.54, stock=27),
    # Smoked Salmon
    ProductStore(store_id=2, product_id=6, price=8.04, stock=88),
    ProductStore(store_id=3, product_id=6, price=11.26, stock=21),
    # Whole Grain Bread
    ProductStore(store_id=1, product_id=7, price=4.91, stock=82),
    ProductStore(store_id=2, product_id=7, price=3.17, stock=95),
    ProductStore(store_id=3, product_id=7, price=3.16, stock=28),
    # Hamburger Bun
    ProductStore(store_id=1, product_id=8, price=3.14, stock=89),
    ProductStore(store_id=3, product_id=8, price=3.74, stock=35),
    ProductStore(store_id=4, product_id=8, price=2.90, stock=48),
    # Bagel
    ProductStore(store_id=2, product_id=9, price=3.10, stock=29),
    ProductStore(store_id=3, product_id=9, price=3.46, stock=42),
    # Whole Milk
    ProductStore(store_id=1, product_id=10, price=3.01, stock=23),
    ProductStore(store_id=2, product_id=10, price=3.38, stock=36),
    ProductStore(store_id=3, product_id=10, price=3.79, stock=49),
    ProductStore(store_id=4, product_id=10, price=3.90, stock=62),
    # Gouda Cheese
    ProductStore(store_id=2, product_id=11, price=4.92, stock=43),
    ProductStore(store_id=3, product_id=11, price=4.92, stock=56),
    # Large Eggs
    ProductStore(store_id=1, product_id=12, price=2.93, stock=37),
    ProductStore(store_id=2, product_id=12, price=3.32, stock=50),
    ProductStore(store_id=3, product_id=12, price=3.04, stock=63),
    ProductStore(store_id=4, product_id=12, price=2.60, stock=76),
    # Cream Cheese
    ProductStore(store_id=1, product_id=13, price=2.98, stock=44),
    ProductStore(store_id=4, product_id=13, price=2.63, stock=83),
    # Peanut Butter
    ProductStore(store_id=1, product_id=14, price=4.39, stock=51),
    ProductStore(store_id=3, product_id=14, price=3.48, stock=77),
    ProductStore(store_id=4, product_id=14, price=5.09, stock=90),
    # Raspberry Preserves
    ProductStore(store_id=2, product_id=15, price=5.19, stock=71),
    ProductStore(store_id=3, product_id=15, price=3.61, stock=84),
    # Crackers
    ProductStore(store_id=1, product_id=16, price=2.64, stock=65),
    ProductStore(store_id=2, product_id=16, price=3.18, stock=78),
    ProductStore(store_id=4, product_id=16, price=3.17, stock=24),
    # Fusilli Pasta
    ProductStore(store_id=1, product_id=17, price=2.36, stock=72),
    ProductStore(store_id=3, product_id=17, price=1.87, stock=98),
    ProductStore(store_id=4, product_id=17, price=2.26, stock=31),
    # Mixed Seafood
    ProductStore(store_id=2, product_id=18, price=11.14, stock=92),
    ProductStore(store_id=4, product_id=18, price=9.31, stock=38),
    # Frozen Pizza
    ProductStore(store_id=1, product_id=19, price=6.97, stock=86),
    ProductStore(store_id=3, product_id=19, price=7.93, stock=32),
    ProductStore(store_id=4, product_id=19, price=7.81, stock=45),
    # Vanilla Ice Cream
    ProductStore(store_id=1, product_id=20, price=5.15, stock=93),
    ProductStore(store_id=2, product_id=20, price=5.36, stock=26),
    ProductStore(store_id=4, product_id=20, price=3.98, stock=52),
    # Basil Pesto
    ProductStore(store_id=2, product_id=21, price=4.32, stock=33),
    ProductStore(store_id=3, product_id=21, price=5.65, stock=46),
    # Ketchup
    ProductStore(store_id=1, product_id=22, price=2.95, stock=27),
    ProductStore(store_id=3, product_id=22, price=2.59, stock=53),
    ProductStore(store_id=4, product_id=22, price=3.15, stock=66),
    # Mayonnaise
    ProductStore(store_id=1, product_id=23, price=3.95, stock=34),
    ProductStore(store_id=2, product_id=23, price=3.90, stock=47),
    ProductStore(store_id=4, product_id=23, price=3.38, stock=73),
]

def seed_db(session):
    """Add the starting rows. Owners and vets first, then pets, then appointments,
    so every foreign key points at a row that already exists."""
    session.add_all(STORES)
    session.flush()
    session.add_all(DEPARTMENTS)
    session.flush()
    session.add_all(PRODUCTS)
    session.flush()
    session.add_all(RECIPES)
    session.flush()
    session.add_all(INRECIPES)
    session.add_all(PRODUCTSTORES)
    session.commit()