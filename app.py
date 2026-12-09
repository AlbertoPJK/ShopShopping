"""
The main file that runs the app.
Run it with: python app.py
"""

from database import init_db, session
from models import Department
from seed import seed_db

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


def main():
    show_home_page()
    choice = get_home_choice()

    # What happens after the choice is out of scope for this feature.
    # Feature #4 (Recipes Page) will replace the first print.
    if choice == "1":
        print("Going to Recipes...")
    else:
        print("Going to Departments...")


if __name__ == "__main__":
    init_db()
    main()