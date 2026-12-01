import pytest

from my_package import greet


def test_greets_by_name() -> None:
    assert greet("world") == "Hello, world!"


def test_rejects_empty_name() -> None:
    with pytest.raises(ValueError):
        greet(" ")
