numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


def is_even(x):
    return x % 2 == 0


def is_greater_than_20(x):
    return x * x > 20


result = [x * x for x in numbers if is_even(x) and is_greater_than_20(x)]

print(result)

