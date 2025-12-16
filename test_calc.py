import pytest

from calc import add, divide


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_divide():
    assert divide(10, 2) == 5
    assert divide(7.5, 2.5) == 3


def test_divide_by_zero():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(1, 0)


@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 5),
    (0, 0, 0),
    (-5, 5, 0),
    (1.5, 2.5, 4.0),
    (10**18, 1, 10**18 + 1),
])
def test_add_parametrized(a, b, expected):
    """Parameterized tests for add() with integers and floats and big ints."""
    assert add(a, b) == expected


def test_add_commutative():
    """Addition should be commutative for numeric inputs."""
    assert add(7, 3) == add(3, 7)


def test_divide_more_cases():
    assert divide(0, 5) == 0
    assert divide(-9, 3) == -3
    # repeating decimal
    assert divide(1, 3) == pytest.approx(1 / 3)


def test_divide_with_non_numeric_raises_typeerror():
    """Passing non-numeric inputs should raise a TypeError from the division operation."""
    with pytest.raises(TypeError):
        divide("6", "2")

