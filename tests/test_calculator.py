import pytest
from calculator import Calculator

calculator = Calculator()

@pytest.mark.parametrize("a,b,expected", [
    (0, 0, 0), (1, 0.2, 1.2), (-5, 3, -2),
])
def test_add(a, b, expected):
    assert calculator.add(a, b) == pytest.approx(expected)

@pytest.mark.parametrize("a,b,expected", [
    (5, 3, 2), (3, 5, -2), (-5, -3, -2), (0, 5, -5),
    (5, 0, 5), (2.5, 1.2, 1.3), (-2.5, 1.5, -4),
])
def test_subtract(a, b, expected):
    assert calculator.subtract(a, b) == pytest.approx(expected)

@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 6), (-2, 3, -6), (-2, -3, 6), (0, 5, 0),
    (5, 0, 0), (2.5, 2, 5), (-2.5, 2, -5),
])
def test_multiply(a, b, expected):
    assert calculator.multiply(a, b) == pytest.approx(expected)

@pytest.mark.parametrize("a,b,expected", [
    (10, 2, 5), (-10, 2, -5), (10, -2, -5), (0, 5, 0),
    (5, 2, 2.5), (1, 3, 1 / 3), (-9, -3, 3),
])
def test_divide(a, b, expected):
    assert calculator.divide(a, b) == pytest.approx(expected)

@pytest.mark.parametrize("a,b", [(10, 0), (-10, 0), (0, 0)])
def test_divide_by_zero(a, b):
    with pytest.raises(ZeroDivisionError):
        calculator.divide(a, b)

@pytest.mark.parametrize("number,expected", [
    (-7, False), (0, False), (1, False), (2, True), (3, True),
    (4, False), (9, False), (17, True), (49, False), (97, True),
])
def test_is_prime_number(number, expected):
    assert calculator.is_prime_number(number) is expected
