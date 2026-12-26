def factorial(number):
    if number < 0:
        return "Factorial is not defined for negative numbers"
    
    result = 1
    for i in range(1, number + 1):
        result = result * i
    return result

print(factorial(5))
print(factorial(4))
print(factorial(0))
print(factorial(-3))




