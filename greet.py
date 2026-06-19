def greet(name: str) -> str:
    """Return a greeting for the given name."""
    if not name:
        raise ValueError("name must not be empty")
    return f"Hello, {name}!"


def greet_many(names: list[str]) -> list[str]:
    """Return a greeting for each name in the list."""
    return [greet(name) for name in names]


if __name__ == "__main__":
    print(greet("World"))
