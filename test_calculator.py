# test_calculator.py
import pytest

from calculator import Calculator


@pytest.fixture
def calc() -> Calculator:
    return Calculator()


# ---------- Базовые тесты (starter) ----------
def test_add(calc):
    assert calc.add(2, 3) == 5


def test_subtract(calc):
    assert calc.subtract(10, 4) == 6


def test_multiply(calc):
    assert calc.multiply(3, 5) == 15


def test_divide(calc):
    assert calc.divide(10, 2) == 5


def test_divide_by_zero_raises(calc):
    with pytest.raises(ValueError):
        calc.divide(1, 0)


# ---------- Новые параметризованные тесты ----------
@pytest.mark.parametrize(
    "a, b, expected",
    [
        (1.5, 0.5, 3.0),       # дробные числа
        (7, 2, 3.5),           # результат дробный
        (-9, 3, -3.0),         # отрицательное делимое
        (-9, -3, 3.0),         # оба отрицательных
        (0, 5, 0.0),           # ноль в числителе
    ],
)
def test_divide_parametrized(calc, a, b, expected):
    assert calc.divide(a, b) == pytest.approx(expected)


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (0, 0, 0),
        (-2, 5, 3),
        (0.1, 0.2, 0.3),
        (1e9, 1, 1_000_000_001),
    ],
)
def test_add_parametrized(calc, a, b, expected):
    assert calc.add(a, b) == pytest.approx(expected)


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (5, 3, 2),
        (3, 5, -2),            # ловит баг с перепутанным порядком
        (0, 0, 0),
        (-1, -1, 0),
    ],
)
def test_subtract_parametrized(calc, a, b, expected):
    assert calc.subtract(a, b) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 6),
        (7, 8, 56),            # ловит захардкоженное 4.0
        (-2, 3, -6),
        (0, 100, 0),
        (0.5, 4, 2.0),
    ],
)
def test_multiply_parametrized(calc, a, b, expected):
    assert calc.multiply(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a", [0, 1, -5, 3.14])
def test_divide_by_zero_parametrized(calc, a):
    with pytest.raises(ValueError):
        calc.divide(a, 0)
