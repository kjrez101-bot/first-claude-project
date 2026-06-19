from greet import greet, greet_many


def test_greet_basic():
    assert greet("Alice") == "Hello, Alice!"


def test_greet_empty_raises():
    try:
        greet("")
        assert False, "expected ValueError"
    except ValueError:
        pass


def test_greet_many():
    assert greet_many(["Alice", "Bob"]) == ["Hello, Alice!", "Hello, Bob!"]


def test_greet_many_empty_list():
    assert greet_many([]) == []
