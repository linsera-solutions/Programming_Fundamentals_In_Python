'Problem 01: Print numbers from 1 to 10'

'''for loop
for number in range(1,10):
    print(number)
    
Reverse counting
for number in range(10, 0, -1):
    print(number)'''
    
'''Problem 2 Even and odd numbers %
for number in range(1, 21):
    if number % 2 == 0:
        print(number)
        
'odd numbers'
for number in range (1, 21):
    if number % 2 !=0:
        print(number)
        
        'write a code to print 1 to 100 numbers which are divisible by 5 and 3'
for number in range(1, 101):
    if number % 5 == 0 and number % 3 == 0:
        print(number)


'Problem 3: multiplication'
number = int(input("Enter a number:"))
for i in range (1,11):
    result = number * i
    print(number, "x", i, "=", result)
    
'Sum and counting'

n = int(input("Enter a number:"))
total = 0
for number in range(1, n+1):
    total = total + number
    print("Total: ", total)


'Problem Count numbers divisible by 3'

count = 0
for number in range(1, 51):
    if number % 3 == 0:
        count += 1
print("Count of numbers divisible by 3:", count)


'Factorial'

number = int(input("Enter a number:"))
factorial = 1
if number < 0:
    print("Factorial does not exist for negative numbers.")
else:
    for i in range(1, number + 1):
        factorial *= i
    print("Factorial of", number, "is", factorial)'''
    
    
'rectangle of stars'


for row in range(4):
    for column in range(5):
        print("*", end=" ")
    print()
    
    
    for number in range(1,10):
        print(number, end=" ")
        
        for number in range(1, 6):
            total = total + number
            print("Total: ", total)