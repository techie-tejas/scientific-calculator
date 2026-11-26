from calculator import add, divide, evaluate_expression, multiply, subtract


def test_basic_ops():
    assert add(2, 3) == 5
    assert subtract(5, 3) == 2
    assert multiply(2, 3) == 6
    assert divide(6, 3) == 2


def test_evaluate():
    assert evaluate_expression("2 + 3 * 4") == 14
    assert evaluate_expression("sqrt(16)") == 4.0
