"""
Queries for the recipes pages. Every function takes a session and returns
plain data, with no printing or input, so each one can be tested on its own.
"""

from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal

from sqlalchemy import func, select

from models import InRecipe, Product, ProductStore, Recipe, Store


def line_cost(unit_price, quantity):
    """Price of buying `quantity` of something at `unit_price`, rounded half-up to the cent."""
    cost = Decimal(str(unit_price)) * Decimal(str(quantity))
    return float(cost.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


@dataclass
class ShoppingItem:
    """One line of a recipe's shopping list: what to buy and the cheapest place to buy it."""
    measurement: str
    product_name: str
    store_name: str
    unit_price: float
    quantity: float

    @property
    def cost(self):
        return line_cost(self.unit_price, self.quantity)


def get_all_recipes(session):
    """Returns every recipe, in id order."""
    return session.scalars(select(Recipe).order_by(Recipe.id)).all()


def get_cheapest_recipe_totals(session):
    """
    Returns {recipe_id: total} where total is the cost of buying every
    ingredient at whichever store sells it cheapest.
    Joins in_recipe -> product_store_stats (cheapest price of each product).
    """
    cheapest = (
        select(ProductStore.product_id, func.min(ProductStore.price).label("best_price"))
        .group_by(ProductStore.product_id)
        .subquery()
    )
    rows = session.execute(
        select(InRecipe.recipe_id, cheapest.c.best_price, InRecipe.quantity)
        .join(cheapest, cheapest.c.product_id == InRecipe.product_id)
    ).all()
    totals = {}
    for recipe_id, best_price, quantity in rows:
        totals[recipe_id] = totals.get(recipe_id, 0) + line_cost(best_price, quantity)
    return {recipe_id: round(total, 2) for recipe_id, total in totals.items()}


def get_recipe_shopping_list(session, recipe_id):
    """
    Returns a ShoppingItem for each ingredient of the recipe, in recipe order,
    with the store that sells it cheapest (ties go to the store name first
    in alphabetical order).
    Joins in_recipe -> products -> product_store_stats -> stores.
    """
    ranked = (
        select(
            ProductStore.product_id,
            ProductStore.price,
            Store.name.label("store_name"),
            func.row_number()
            .over(partition_by=ProductStore.product_id, order_by=(ProductStore.price, Store.name))
            .label("rank"),
        )
        .join(Store, Store.id == ProductStore.store_id)
        .subquery()
    )
    rows = session.execute(
        select(InRecipe.measurement, Product.name, ranked.c.store_name, ranked.c.price, InRecipe.quantity)
        .join(Product, Product.id == InRecipe.product_id)
        .join(ranked, (ranked.c.product_id == InRecipe.product_id) & (ranked.c.rank == 1))
        .where(InRecipe.recipe_id == recipe_id)
        .order_by(InRecipe.position)
    ).all()
    return [ShoppingItem(*row) for row in rows]
