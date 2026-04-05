from math_utils import MathUtils


def test_add():
    assert MathUtils.add(2, 3) == 5


def test_add_negative():
    assert MathUtils.add(-2, -3) == -5


def test_subtract():
    assert MathUtils.subtract(10, 4) == 6


def test_subtract_negative():
    assert MathUtils.subtract(3, 5) == -2


def test_multiply():
    assert MathUtils.multiply(3, 5) == 15


def test_multiply_by_zero():
    assert MathUtils.multiply(7, 0) == 0


def test_divide():
    assert MathUtils.divide(10, 2) == 5.0


def test_divide_fraction():
    assert MathUtils.divide(7, 2) == 3.5


def test_divide_by_zero():
    assert MathUtils.divide(10, 0) == -1.0