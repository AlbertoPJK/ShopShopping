"""Tests for recipe_queries.py, on a tiny hand-made database where every answer is known."""

import pytest

from models import Department, InRecipe, Product, ProductStore, Recipe, Store
from recipe_queries import (
    ShoppingItem,
    get_all_recipes,
    get_cheapest_recipe_totals,
    get_recipe_shopping_list,
    line_cost,
)


@pytest.fixture
def small_db(session):
    """
    Three stores, three products, two recipes.
      Lemon:   Aldi 0.50, Costco 0.50, Whole Foods 0.90  -> tie, Aldi wins alphabetically
      Salmon:  Costco 9.99, Whole Foods 12.99            -> Costco
      Butter:  Whole Foods 4.00 only                     -> Whole Foods
    """
    session.add(Department(id=1, name="Produce"))
    session.add_all([Store(id=1, name="Whole Foods"), Store(id=2, name="Costco"), Store(id=3, name="Aldi")])
    session.add_all([
        Product(id=1, name="Lemon", department_id=1),
        Product(id=2, name="Salmon Fillet (per lb)", department_id=1),
        Product(id=3, name="Butter (1 lb)", department_id=1),
    ])
    session.add_all([
        ProductStore(store_id=3, product_id=1, price=0.50, stock=10),
        ProductStore(store_id=2, product_id=1, price=0.50, stock=10),
        ProductStore(store_id=1, product_id=1, price=0.90, stock=10),
        ProductStore(store_id=2, product_id=2, price=9.99, stock=10),
        ProductStore(store_id=1, product_id=2, price=12.99, stock=10),
        ProductStore(store_id=1, product_id=3, price=4.00, stock=10),
    ])
    salmon = Recipe(id=1, name="Lemon Butter Salmon", description="Salmon.", steps="Cook.\nEat.")
    salmon.ingredients = [
        InRecipe(product_id=2, position=1, measurement="1 1/2 lb", quantity=1.5),
        InRecipe(product_id=1, position=2, measurement="2", quantity=2),
        InRecipe(product_id=3, position=3, measurement="3 tbsp", quantity=1),
    ]
    lemonade = Recipe(id=2, name="Lemonade", description="Sour.", steps="Squeeze.")
    lemonade.ingredients = [InRecipe(product_id=1, position=1, measurement="6", quantity=6)]
    session.add_all([lemonade, salmon])
    session.commit()
    return session


def test_line_cost_rounds_half_up():
    assert line_cost(3.99, 1.5) == 5.99  # 5.985
    assert line_cost(0.50, 2) == 1.00
    assert line_cost(3.99, 0.25) == 1.00  # 0.9975


def test_get_all_recipes_in_id_order(small_db):
    assert [r.name for r in get_all_recipes(small_db)] == ["Lemon Butter Salmon", "Lemonade"]


def test_cheapest_totals_use_cheapest_store_for_each_ingredient(small_db):
    # Salmon 1.5 x 9.99 = 14.99 (14.985 rounded up), lemons 2 x 0.50, butter 4.00
    assert get_cheapest_recipe_totals(small_db) == {1: 19.99, 2: 3.00}


def test_shopping_list_in_recipe_order_with_cheapest_store(small_db):
    items = get_recipe_shopping_list(small_db, 1)
    assert items == [
        ShoppingItem("1 1/2 lb", "Salmon Fillet (per lb)", "Costco", 9.99, 1.5),
        ShoppingItem("2", "Lemon", "Aldi", 0.50, 2),
        ShoppingItem("3 tbsp", "Butter (1 lb)", "Whole Foods", 4.00, 1),
    ]


def test_shopping_list_costs_add_up_to_the_total(small_db):
    items = get_recipe_shopping_list(small_db, 1)
    assert [item.cost for item in items] == [14.99, 1.00, 4.00]
    assert round(sum(item.cost for item in items), 2) == get_cheapest_recipe_totals(small_db)[1]


def test_shopping_list_for_unknown_recipe_is_empty(small_db):
    assert get_recipe_shopping_list(small_db, 99) == []
