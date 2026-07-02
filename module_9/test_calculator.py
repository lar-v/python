import pytest
from task_9_5 import calculate


@pytest.mark.parametrize('a, b, operation, expected', [
    (1.0, 2.0, '*', 2.0),
    (5.0, 3.0, '+', 8.0),
    (10.0, 2.0, '/', 5.0)
])

def test_calculation(a: float, b: float, operation: str, expected: float):
    calculations = calculate(a, b, operation)
    assert calculations == expected
