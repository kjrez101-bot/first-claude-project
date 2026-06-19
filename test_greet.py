from greet import greet


def test_greet_basic():
    assert greet("Alice") == "Hello, Alice!"


def test_greet_empty_raises():
    try:
        greet("")
        assert False, "expected ValueError"
    except ValueError:
        pass
