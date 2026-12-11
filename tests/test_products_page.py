from app import format_product_entry, get_products_choice
from product_queries import PAGE_SIZE, count_department_products, get_department_products


def test_pages_are_alphabetical_and_sized(seeded_session):
    first = get_department_products(seeded_session, 1, 0)
    second = get_department_products(seeded_session, 1, 1)
    assert len(first) == PAGE_SIZE and len(second) == PAGE_SIZE
    names = [e.name.lower() for e in first + second]
    assert names == sorted(names)


def test_pages_cover_every_product_once(seeded_session):
    total = count_department_products(seeded_session, 1)
    pages = -(-total // PAGE_SIZE)
    seen = [e.name for p in range(pages) for e in get_department_products(seeded_session, 1, p)]
    assert len(seen) == total == len(set(seen))
    assert get_department_products(seeded_session, 1, pages) == []


def test_listings_cheapest_first(seeded_session):
    for entry in get_department_products(seeded_session, 2, 0):
        prices = [l.price for l in entry.listings]
        assert prices == sorted(prices)


def test_format_entry(seeded_session):
    text = format_product_entry(1, get_department_products(seeded_session, 1, 0)[0])
    assert text.startswith("  1. ") and "$" in text and "in stock" in text


def test_choice_only_accepts_shown_options(monkeypatch, capsys):
    answers = iter(["p", "x", "n"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))
    assert get_products_choice(0, 3) == "n"
    assert capsys.readouterr().out.count("not an option") == 2
