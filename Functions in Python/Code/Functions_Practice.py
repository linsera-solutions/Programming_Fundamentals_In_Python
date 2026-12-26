def greet(name):
    return f"Hello {name}!"


def square(number):
    return number * number


def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"


def find_max(a, b):
    if a > b:
        return a
    elif b > a:
        return b
    else:
        return "Both numbers are equal"


def calculate_average(a, b, c):
    return (a + b + c) / 3


def factorial(number):
    if number < 0:
        return "Factorial is not defined for negative numbers"

    result = 1
    for i in range(1, number + 1):
        result *= i

    return result


# Sample outputs
print(greet("Ali"))
print(square(5))
print(check_even_odd(8))
print(find_max(10, 40))
print(calculate_average(10, 20, 30))
print(factorial(5))