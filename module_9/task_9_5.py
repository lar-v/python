def calculate(a: float, b: float, operation: str):
    operations = ['+', '-', '*', '/']
    while operation not in operations:
        print('Please enter valid operation')
        operation = str(input())
    match operation:
        case '+':
            return a + b
        case '-':
            return a - b
        case '*':
            return a * b
        case '/':
            return a / b if b != 0 else 'Error u can\'t divide by zero'
        case _:
            return 'Please enter valid operation'