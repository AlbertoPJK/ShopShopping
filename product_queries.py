"""
Queries for the department products page. Every function takes a session and
returns plain data, with no printing or input, so each one can be tested on its own.
"""

from dataclasses import dataclass

from sqlalchemy import func, select

from models import Product, ProductStore, Store

PAGE_SIZE = 10


@dataclass
class StoreListing:
    """One store that sells a product, with its price and how many are in stock."""
    store_name: str
    price: float
    stock: int

    @property
    def in_stock(self):
        return self.stock > 0


@dataclass
class ProductEntry:
    """A product and every store that sells it."""
    name: str
    listings: list


def count_department_products(session, department_id):
    """How many products are in the department."""
    return session.scalar(
        select(func.count()).select_from(Product).where(Product.department_id == department_id)
    )


def get_department_products(session, department_id, page, page_size=PAGE_SIZE):
    """
    Returns one page of the department's products, alphabetically (page 0 is the first).
    Each product carries its store listings, cheapest first.
    """
    products = session.scalars(
        select(Product)
        .where(Product.department_id == department_id)
        .order_by(func.lower(Product.name), Product.id)
        .limit(page_size)
        .offset(page * page_size)
    ).all()

    entries = []
    for product in products:
        rows = session.execute(
            select(Store.name, ProductStore.price, ProductStore.stock)
            .join(ProductStore, ProductStore.store_id == Store.id)
            .where(ProductStore.product_id == product.id)
            .order_by(ProductStore.price, Store.name)
        ).all()
        entries.append(ProductEntry(product.name, [StoreListing(*row) for row in rows]))
    return entries
