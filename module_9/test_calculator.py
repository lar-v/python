import pytest
from task_9_5 import calculate

@pytest.mark.parametrize('a, b, operation, expected', [
    (2.0, 0.0, '/', 'Error u can\'t divide by zero'),
    (2.0, 3.0, '+', 5.0),
    (10.0, 4.0, '-', 6.0),
    (6.0, 7.0, '*', 42.0),
    (10.0, 2.0, '/', 5.0),
    (0.0, 5.0, '+', 5.0),
    (5.0, 0.0, '-', 5.0),
    (0.0, 5.0, '*', 0.0),
    (0.0, 5.0, '/', 0.0),
    (-5.0, -3.0, '+', -8.0),
    (-5.0, 3.0, '*', -15.0),
    (5.0, -2.0, '-', 7.0),
    (1000000.0, 1000000.0, '*', 1000000000000.0),
])

def test_calculation(a: float, b: float, operation: str, expected: float):
    calculations = calculate(a, b, operation)
    assert calculations == expected
