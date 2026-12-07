from app import get_home_choice


def test_valid_choice(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "1")
    assert get_home_choice() == "1"


def test_invalid_then_valid(monkeypatch, capsys):
    answers = iter(["hello", "3", "2"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))
    assert get_home_choice() == "2"
    assert "not an option" in capsys.readouterr().out