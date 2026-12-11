"""
Code to fill the database with sample data.

The raw data lives in the seed_data/ folder:
  - products.csv   the 1000 products, their department and typical price
  - catalog.py     departments and the 10 stores' pricing personalities
  - recipes.py     the 30 recipes

Store prices are generated from each store's personality with a fixed
random seed, so every run produces exactly the same database.
"""

import csv
import math
import random
from pathlib import Path

from models import Department, Product, Store, Recipe, InRecipe, ProductStore
from seed_data.catalog import ALL, DEPARTMENTS, STORE_PROFILES
from seed_data.recipes import RECIPES

PRODUCTS_CSV = Path(__file__).parent / "seed_data" / "products.csv"
RANDOM_SEED = 2026

# Chance a store stocks a product in one of its focus departments,
# and a specialty product in one of its specialty departments.
FOCUS_COVERAGE = 0.95
SPECIALTY_COVERAGE = 0.75


def read_product_rows(path=PRODUCTS_CSV):
    """Reads products.csv and returns a list of dicts with typed values."""
    with open(path, newline="") as f:
        return [
            {
                "id": int(row["id"]),
                "name": row["name"],
                "department_id": int(row["department_id"]),
                "typical_price": float(row["typical_price"]),
                "specialty": row["specialty"] == "1",
            }
            for row in csv.DictReader(f)
        ]


def retail_price(amount):
    """Rounds a price the way shelf tags do: down to the dime, ending in 9. Never below $0.29."""
    return max(0.29, round(math.floor(amount * 10) / 10 + 0.09, 2))


def carry_chance(profile, row):
    """How likely a store (profile) is to stock a product (row), from 0 to 1."""
    department = row["department_id"]
    if row["specialty"]:
        if profile.specialty == ALL or department in profile.specialty:
            return SPECIALTY_COVERAGE
        return 0.0
    if department in profile.focus:
        return FOCUS_COVERAGE
    return profile.coverage


def build_store_listings(product_rows, profiles=STORE_PROFILES, seed=RANDOM_SEED):
    """
    Decides which stores sell each product and at what price.
    Every product ends up in at least one store that is allowed to carry it.
    Returns a list of ProductStore rows.
    """
    rng = random.Random(seed)
    listings = []
    for row in product_rows:
        carriers = [p for p in profiles if rng.random() < carry_chance(p, row)]
        if not carriers:
            allowed = [p for p in profiles if carry_chance(p, row) > 0]
            carriers = [rng.choice(allowed)]
        for profile in carriers:
            price = row["typical_price"] * profile.price_factor * rng.uniform(0.92, 1.08)
            listings.append(ProductStore(
                store_id=profile.id,
                product_id=row["id"],
                price=retail_price(price),
                stock=rng.randint(5, 150),
            ))
    return listings


def build_recipes(recipe_data, product_ids_by_name):
    """
    Turns the recipe dicts into Recipe objects with their InRecipe rows.
    Raises ValueError if a recipe uses a product name that doesn't exist.
    """
    recipes = []
    for recipe_id, data in enumerate(recipe_data, start=1):
        recipe = Recipe(
            id=recipe_id,
            name=data["name"],
            description=data["description"],
            steps="\n".join(data["steps"]),
        )
        for position, (measurement, product_name, quantity) in enumerate(data["ingredients"], start=1):
            if product_name not in product_ids_by_name:
                raise ValueError(f'{data["name"]}: unknown product "{product_name}"')
            recipe.ingredients.append(InRecipe(
                product_id=product_ids_by_name[product_name],
                position=position,
                measurement=measurement,
                quantity=quantity,
            ))
        recipes.append(recipe)
    return recipes


def seed_db(session):
    """Adds the starting rows. Departments and stores first, then products,
    then the rows that point at them, so every foreign key already exists."""
    product_rows = read_product_rows()

    session.add_all(Department(id=i, name=name) for i, name in DEPARTMENTS)
    session.add_all(Store(id=p.id, name=p.name) for p in STORE_PROFILES)
    session.flush()
    session.add_all(
        Product(id=r["id"], name=r["name"], department_id=r["department_id"]) for r in product_rows
    )
    session.flush()
    session.add_all(build_store_listings(product_rows))
    session.add_all(build_recipes(RECIPES, {r["name"]: r["id"] for r in product_rows}))
    session.commit()
