def greet(name: str) -> str:
    """Return a greeting for ``name``. Replace this with the real API.

    >>> greet("world")
    'Hello, world!'
    """
    if not name.strip():
        raise ValueError("name must not be empty")
    return f"Hello, {name}!"
