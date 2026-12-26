''' students = ["Ali", "Sara", "Ahmed", "Ayesha"]

print(students)


numbers = [10, 20, 30, 20]

print(numbers)


fruits = ["Apple", "Banana", "Mango", "Orange"]

print(fruits[0])
print(fruits[1])
print(fruits[2])
print(fruits[-3])


fruits = ["Apple", "Banana", "Mango"]

fruits[1] = "Grapes"

print(fruits)

fruits = ["Apple", "Banana", "Mango"]

fruits.append("Orange")

print(fruits)

fruits = ["Apple", "Banana", "Mango"]

fruits.insert(1, "Orange")

print(fruits)

fruits = ["Apple", "Banana"]

more_fruits = ["Mango", "Orange"]

fruits.extend(more_fruits)

print(fruits)

numbers = [1, 2]

numbers.append([3, 4])

print(numbers)


fruits = ["Apple", "Banana", "Mango", "Orange"]

fruits.remove("Banana")

print(fruits)


fruits = ["Apple", "Banana", "Mango", "Orange"]

removed_item = fruits.pop()

print("Removed:", removed_item)
print("Updated list:", fruits)


fruits = ["Apple", "Banana", "Mango"]

del fruits[1]

print(fruits)

marks = [75, 80, 90, 65, 85]

print(len(marks))
print(max(marks))
print(min(marks))
print(sum(marks))'''

students = ["Ali", "Sara", "Ahmed", "Ayesha"]

for student in students:
    print(student)
    
students = ["Ali", "Sara", "Ahmed"]

for index, student in enumerate(students):
    print(index, student)