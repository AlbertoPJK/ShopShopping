from app import (
    PAGE_WIDTH,
    format_price,
    format_recipe_entry,
    format_shopping_item,
    get_recipe_choice,
    short_name,
)
from models import Recipe
from recipe_queries import ShoppingItem

RECIPES = [
    Recipe(id=1, name="Tuscan Butter Salmon", description="Golden salmon in garlic cream.", steps="Sear."),
    Recipe(id=2, name="Pad Thai", description="Tamarind noodles.", steps="Toss."),
    Recipe(id=3, name="Lava Cakes", description="Molten chocolate.", steps="Bake."),
]


def test_valid_number(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "2")
    assert get_recipe_choice(RECIPES) is RECIPES[1]


def test_back(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "b")
    assert get_recipe_choice(RECIPES) is None


def test_invalid_then_valid(monkeypatch, capsys):
    answers = iter(["soup", "0", "4", "B", "3"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))
    assert get_recipe_choice(RECIPES) is RECIPES[2]
    assert "not an option" in capsys.readouterr().out


def test_format_price():
    assert format_price(4.5) == "$4.50"
    assert format_price(1234.5) == "$1,234.50"


def test_short_name_drops_package_size():
    assert short_name("Boneless Skinless Chicken Thighs (per lb)") == "Boneless Skinless Chicken Thighs"
    assert short_name("Garlic Bulb") == "Garlic Bulb"


def test_recipe_entry_has_number_name_price_and_description():
    entry = format_recipe_entry(1, RECIPES[0], 23.4)
    first_line, description = entry.split("\n", 1)
    assert first_line.startswith(" 1. Tuscan Butter Salmon ")
    assert first_line.endswith(" $23.40")
    assert len(first_line) == PAGE_WIDTH
    assert "Golden salmon in garlic cream." in description


def test_shopping_item_shows_measurement_store_and_cost():
    item = ShoppingItem("1 1/2 lb", "Atlantic Salmon Fillet (per lb)", "Costco", 9.99, 1.5)
    first, second = format_shopping_item(1, item).split("\n")
    assert first == " 1. Atlantic Salmon Fillet - 1 1/2 lb"
    assert "Buy at Costco" in second
    assert second.endswith("$14.99")
