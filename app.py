"""
The main file that runs the app.
Run it with: python app.py
"""

import textwrap

from database import init_db, session
from models import Department
from product_queries import PAGE_SIZE, count_department_products, get_department_products
from recipe_queries import get_all_recipes, get_cheapest_recipe_totals, get_recipe_shopping_list

PAGE_WIDTH = 72

def show_home_page():
    """Prints the home page header and the two options."""
    print()
    print("=" * 40)
    print("              HOME PAGE")
    print("=" * 40)
    print("1. Recipes      - see recipes, what they cost and where to buy them")
    print("2. Departments  - see departments and the products in nearby stores")
    print()


def get_home_choice():
    """
    Asks the user to pick 1 or 2.
    If they type anything else, it tells them and asks again.
    Returns the choice as a string: "1" or "2".
    """
    while True:
        choice = input("Enter 1 or 2: ").strip()
        if choice in ("1", "2"):
            return choice
        print(f'"{choice}" is not an option. Please type 1 or 2 and try again.')


def show_departments_page(departments):
    """Prints the departments page header and the list of departments."""
    print()
    print("=" * 40)
    print("           DEPARTMENTS PAGE")
    print("=" * 40)
    for i in range(len(departments)):
        print(f"{i + 1}. {departments[i].name}")
    print("b. Back - return to the home page")
    print()


def get_department_choice(departments):
    """
    Asks the user to pick a department number or "b" to go back.
    If they type anything else, it asks again.
    Returns the chosen Department, or None if they chose to go back.
    """
    while True:
        choice = input(f"Enter a department number (1-{len(departments)}) or 'b' to go back: ").strip()
        if choice == "b":
            return None
        if choice.isdigit() and 1 <= int(choice) <= len(departments):
            return departments[int(choice) - 1]
        print(f'"{choice}" is not an option. Please try again.')


def departments_page():
    """Shows the departments page. Returns when the user goes back."""
    departments = session.query(Department).order_by(Department.id).all()
    while True:
        show_departments_page(departments)
        department = get_department_choice(departments)
        if department is None:
            return
        products_page(department)


def format_price(amount):
    """Formats a number as dollars, e.g. 4.5 -> "$4.50"."""
    return f"${amount:,.2f}"


def short_name(product_name):
    """Drops the package size from a product name: "Lemon Juice (15 oz)" -> "Lemon Juice"."""
    return product_name.split(" (")[0]


def dotted_line(left, right, indent=0):
    """Joins two pieces of text with a row of dots so the right side lines up at PAGE_WIDTH."""
    left = " " * indent + left + " "
    right = " " + right
    return left + "." * max(3, PAGE_WIDTH - len(left) - len(right)) + right


def wrap(text, indent):
    """Wraps text to the page width, indenting every line."""
    pad = " " * indent
    return textwrap.fill(text, PAGE_WIDTH, initial_indent=pad, subsequent_indent=pad)


def format_recipe_entry(number, recipe, total):
    """The numbered recipe name with its cheapest total, and its description underneath."""
    title = dotted_line(f"{number:>2}. {recipe.name}", format_price(total))
    return title + "\n" + wrap(recipe.description, 6)


def format_shopping_item(number, item):
    """An ingredient with its measurement, then the cheapest store and price underneath."""
    first = f"{number:>2}. {short_name(item.product_name)} - {item.measurement}"
    second = dotted_line(f"Buy at {item.store_name}", format_price(item.cost), indent=6)
    return first + "\n" + second


def show_recipes_page(recipes, totals):
    """Prints the recipes page header and every recipe with its cheapest total."""
    print()
    print("=" * PAGE_WIDTH)
    print("RECIPES".center(PAGE_WIDTH))
    print("Prices are the cheapest total, buying each ingredient where it costs least".center(PAGE_WIDTH))
    print("=" * PAGE_WIDTH)
    for i in range(len(recipes)):
        print(format_recipe_entry(i + 1, recipes[i], totals.get(recipes[i].id, 0)))
        print()
    print("b. Back - return to the home page")
    print()


def get_recipe_choice(recipes):
    """
    Asks the user to pick a recipe number or "b" to go back.
    If they type anything else, it asks again.
    Returns the chosen Recipe, or None if they chose to go back.
    """
    while True:
        choice = input(f"Enter a recipe number (1-{len(recipes)}) or 'b' to go back: ").strip()
        if choice == "b":
            return None
        if choice.isdigit() and 1 <= int(choice) <= len(recipes):
            return recipes[int(choice) - 1]
        print(f'"{choice}" is not an option. Please try again.')


def show_recipe_page(recipe, items):
    """Prints one recipe: its ingredients with where to buy each one, the total, and the steps."""
    print()
    print("=" * PAGE_WIDTH)
    print(recipe.name.upper().center(PAGE_WIDTH))
    print("=" * PAGE_WIDTH)
    print(wrap(recipe.description, 2))
    print()
    print("INGREDIENTS")
    print("-" * PAGE_WIDTH)
    for i in range(len(items)):
        print(format_shopping_item(i + 1, items[i]))
    print("-" * PAGE_WIDTH)
    print(dotted_line("Cheapest total", format_price(sum(item.cost for item in items)), indent=2))
    print()
    print("HOW TO MAKE IT")
    print("-" * PAGE_WIDTH)
    steps = recipe.steps.splitlines()
    for i in range(len(steps)):
        print(textwrap.fill(steps[i], PAGE_WIDTH, initial_indent=f"{i + 1:>2}. ", subsequent_indent=" " * 4))
    print()


def format_product_entry(number, entry):
    """A numbered product, then each store that sells it with its price and availability."""
    lines = [f"{number:>3}. {short_name(entry.name)}"]
    for listing in entry.listings:
        availability = f"{listing.stock:>3} in stock" if listing.in_stock else "Out of stock"
        lines.append(dotted_line(listing.store_name, f"{format_price(listing.price):>7}  {availability}", indent=6))
    if not entry.listings:
        lines.append("      Not sold at any store")
    return "\n".join(lines)


def show_products_page(department, entries, page, total_pages, first_number, total):
    """Prints the products page header and one page of products with their store prices."""
    print()
    print("=" * PAGE_WIDTH)
    print(f"{department.name.upper()} PRODUCTS".center(PAGE_WIDTH))
    print(f"Page {page + 1} of {total_pages} - {total} products, A to Z".center(PAGE_WIDTH))
    print("=" * PAGE_WIDTH)
    for i in range(len(entries)):
        print(format_product_entry(first_number + i, entries[i]))
        print()
    if page < total_pages - 1:
        print("n. Next 10")
    if page > 0:
        print("p. Previous 10")
    print("b. Back - return to the departments page")
    print()


def get_products_choice(page, total_pages):
    """
    Asks the user for "n" (next page), "p" (previous page) or "b" (back).
    Only the options shown on the page are accepted; anything else asks again.
    Returns "n", "p" or "b".
    """
    valid = ["b"]
    if page > 0:
        valid.append("p")
    if page < total_pages - 1:
        valid.append("n")
    while True:
        choice = input(f"Enter {', '.join(sorted(valid))}: ").strip().lower()
        if choice in valid:
            return choice
        print(f'"{choice}" is not an option. Please try again.')


def products_page(department):
    """Shows a department's products 10 at a time until the user goes back to departments."""
    total = count_department_products(session, department.id)
    total_pages = max(1, -(-total // PAGE_SIZE))
    page = 0
    while True:
        entries = get_department_products(session, department.id, page)
        show_products_page(department, entries, page, total_pages, page * PAGE_SIZE + 1, total)
        choice = get_products_choice(page, total_pages)
        if choice == "b":
            return
        page += 1 if choice == "n" else -1


def recipes_page():
    """Shows the recipes page and opens recipes until the user goes back home."""
    recipes = get_all_recipes(session)
    totals = get_cheapest_recipe_totals(session)
    while True:
        show_recipes_page(recipes, totals)
        recipe = get_recipe_choice(recipes)
        if recipe is None:
            return
        show_recipe_page(recipe, get_recipe_shopping_list(session, recipe.id))
        input("Press Enter to go back to the recipes...")


def main():
    while True:
        show_home_page()
        choice = get_home_choice()

        if choice == "1":
            recipes_page()
        else:
            departments_page()


if __name__ == "__main__":
    init_db()
    main()