from app import get_department_choice
from models import Department

DEPARTMENTS = [
    Department(id=1, name="Produce"),
    Department(id=2, name="Butcher"),
    Department(id=3, name="Dairy"),
]


def test_valid_number(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "2")
    assert get_department_choice(DEPARTMENTS) is DEPARTMENTS[1]


def test_back(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "b")
    assert get_department_choice(DEPARTMENTS) is None


def test_back_uppercase(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "B")
    assert get_department_choice(DEPARTMENTS) is None


def test_invalid_then_valid(monkeypatch):
    answers = iter(["hello", "0", "4", "3"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))
    assert get_department_choice(DEPARTMENTS) is DEPARTMENTS[2]
