from typing import Literal

def calculate(a: float, b: float, operation: Literal['+', '-', '*', '/']):
    match operation:
        case '+':
            return a + b
        case '-':
            return a - b
        case '*':
            return a * b
        case '/':
            return a / b if b != 0 else 'Error u can\'t divide by zero'