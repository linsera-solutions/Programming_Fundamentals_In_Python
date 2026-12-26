def find_max(a, b):
    if a > b:
        return a
    elif b > a:
        return b
    else:
        return "Both numbers are equal"


print(find_max(15, 25))
print(find_max(40, 10))
print(find_max(12, 12))

