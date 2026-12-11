"""Checks that the seed data is complete and consistent."""

import pytest
from sqlalchemy import func, select

from models import Department, InRecipe, Product, ProductStore, Recipe, Store
from recipe_queries import get_cheapest_recipe_totals, get_recipe_shopping_list
from seed import build_recipes, build_store_listings, read_product_rows, retail_price
from seed_data.catalog import STORE_PROFILES

PRODUCT_ROWS = read_product_rows()


def test_there_are_1000_products_with_unique_names():
    assert len(PRODUCT_ROWS) == 1000
    assert len({row["name"].lower() for row in PRODUCT_ROWS}) == 1000
    assert [row["id"] for row in PRODUCT_ROWS] == list(range(1, 1001))


def test_original_products_keep_their_ids():
    by_id = {row["id"]: row for row in PRODUCT_ROWS}
    assert (by_id[1]["name"], by_id[1]["department_id"]) == ("Apple", 1)
    assert (by_id[13]["name"], by_id[13]["department_id"]) == ("Cream Cheese", 4)
    assert (by_id[23]["name"], by_id[23]["department_id"]) == ("Mayonnaise", 7)


def test_counts(seeded_session):
    count = lambda model: seeded_session.scalar(select(func.count()).select_from(model))
    assert count(Department) == 12
    assert count(Store) == 10
    assert count(Product) == 1000
    assert count(Recipe) == 30


def test_every_product_is_sold_somewhere(seeded_session):
    unsold = seeded_session.scalars(
        select(Product.name).where(~Product.store_stats.any())
    ).all()
    assert unsold == []


def test_no_store_sells_everything(seeded_session):
    for store in seeded_session.scalars(select(Store)).all():
        assert 0 < len(store.product_stats) < 1000, store.name


def test_specialty_items_only_at_stores_allowed_to_carry_them():
    specialty = {row["id"]: row["department_id"] for row in PRODUCT_ROWS if row["specialty"]}
    profiles = {p.id: p for p in STORE_PROFILES}
    for listing in build_store_listings(PRODUCT_ROWS):
        if listing.product_id in specialty:
            allowed = profiles[listing.store_id].specialty
            assert allowed == "all" or specialty[listing.product_id] in allowed


def test_store_listings_are_the_same_every_run():
    first = [(l.store_id, l.product_id, l.price, l.stock) for l in build_store_listings(PRODUCT_ROWS)]
    second = [(l.store_id, l.product_id, l.price, l.stock) for l in build_store_listings(PRODUCT_ROWS)]
    assert first == second


def test_budget_stores_are_cheaper_than_premium_stores_on_average():
    def average_ratio(store_id):
        typical = {row["id"]: row["typical_price"] for row in PRODUCT_ROWS}
        ratios = [l.price / typical[l.product_id] for l in build_store_listings(PRODUCT_ROWS) if l.store_id == store_id]
        return sum(ratios) / len(ratios)

    aldi, whole_foods = 7, 2
    assert average_ratio(aldi) < average_ratio(whole_foods)


@pytest.mark.parametrize("amount, expected", [(4.43, 4.49), (1.0, 1.09), (0.10, 0.29), (12.999, 12.99)])
def test_retail_price_ends_in_9(amount, expected):
    assert retail_price(amount) == expected


def test_every_recipe_has_a_description_steps_ingredients_and_a_price(seeded_session):
    totals = get_cheapest_recipe_totals(seeded_session)
    for recipe in seeded_session.scalars(select(Recipe)).all():
        assert len(recipe.description) > 80, recipe.name
        assert len(recipe.steps.splitlines()) >= 3, recipe.name
        assert len(recipe.ingredients) >= 5, recipe.name
        assert totals[recipe.id] > 0, recipe.name
        assert len(get_recipe_shopping_list(seeded_session, recipe.id)) == len(recipe.ingredients)


def test_recipe_names_are_unique(seeded_session):
    names = seeded_session.scalars(select(Recipe.name)).all()
    assert len(names) == len(set(names))


def test_ingredient_positions_run_1_to_n(seeded_session):
    for recipe in seeded_session.scalars(select(Recipe)).all():
        assert [link.position for link in recipe.ingredients] == list(range(1, len(recipe.ingredients) + 1))


def test_build_recipes_rejects_unknown_products():
    data = [{"name": "Mystery Stew", "description": "?", "steps": ["Stir."],
             "ingredients": [("1 cup", "Unicorn Tears", 1)]}]
    with pytest.raises(ValueError, match="Unicorn Tears"):
        build_recipes(data, {"Lemon": 1})
