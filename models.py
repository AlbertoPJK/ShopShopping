"""
The file that holds the schema/classes
that will be used to create objects
and connect to data tables.
"""

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base


class Department(Base):
    __tablename__ = "departments"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]

    products: Mapped[list["Product"]] = relationship(back_populates="department")


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    department_id: Mapped[int] = mapped_column(ForeignKey("departments.id"))

    department: Mapped["Department"] = relationship(back_populates="products")
    recipe_links: Mapped[list["InRecipe"]] = relationship(back_populates="product")
    store_stats: Mapped[list["ProductStore"]] = relationship(back_populates="product")


class Store(Base):
    __tablename__ = "stores"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]

    product_stats: Mapped[list["ProductStore"]] = relationship(back_populates="store")


class Recipe(Base):
    __tablename__ = "recipes"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    description: Mapped[str]
    # One step per line.
    steps: Mapped[str]

    ingredients: Mapped[list["InRecipe"]] = relationship(
        back_populates="recipe", order_by="InRecipe.position"
    )


class InRecipe(Base):
    __tablename__ = "in_recipe"

    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"), primary_key=True)
    recipe_id: Mapped[int] = mapped_column(ForeignKey("recipes.id"), primary_key=True)
    # Where the ingredient appears in the recipe's list (1, 2, 3, ...).
    position: Mapped[int]
    # How much the cook uses, for display, e.g. "3 cloves".
    measurement: Mapped[str]
    # How many of the store's product to buy (pounds for "per lb" products).
    quantity: Mapped[float]

    product: Mapped["Product"] = relationship(back_populates="recipe_links")
    recipe: Mapped["Recipe"] = relationship(back_populates="ingredients")


class ProductStore(Base):
    __tablename__ = "product_store_stats"

    store_id: Mapped[int] = mapped_column(ForeignKey("stores.id"), primary_key=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"), primary_key=True)
    price: Mapped[float]
    stock: Mapped[int]

    store: Mapped["Store"] = relationship(back_populates="product_stats")
    product: Mapped["Product"] = relationship(back_populates="store_stats")
