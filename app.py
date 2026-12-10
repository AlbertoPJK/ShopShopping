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


def show_departments_page(departments):
    """Prints the departments page header and the list of departments."""
    print()
    print("=" * 40)
    print("           DEPARTMENTS PAGE")
    print("=" * 40)
    for number, department in enumerate(departments, start=1):
        print(f"{number}. {department.name}")
    print("B. Back         - return to the home page")
    print()


def get_department_choice(departments):
    """
    Asks the user to pick a department number or "B" to go back.
    If they type anything else, it tells them and asks again.
    Returns the chosen Department, or None if they chose to go back.
    """
    while True:
        choice = input(f"Enter a department number (1-{len(departments)}) or B to go back: ").strip()
        if choice.lower() == "b":
            return None
        if choice.isdigit() and 1 <= int(choice) <= len(departments):
            return departments[int(choice) - 1]
        print(f'"{choice}" is not an option. Please try again.')


def departments_page():
    """Shows the departments page. Returns when the user goes back."""
    departments = session.query(Department).order_by(Department.id).all()
    show_departments_page(departments)
    department = get_department_choice(departments)

    # The ingredients page is out of scope for this feature.
    if department is not None:
        print(f"Going to {department.name} ingredients...")


def main():
    show_home_page()
    choice = get_home_choice()

    # Feature #4 (Recipes Page) will replace the first print.
    if choice == "1":
        print("Going to Recipes...")
    else:
        departments_page()


if __name__ == "__main__":
    init_db()
    main()