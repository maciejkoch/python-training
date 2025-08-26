# example1 = map(lambda x: x * x, [1, 2, 3, 4, 5])
# print(list(example1))


def custom_math(fn, a, b):
    return fn(a, b)


result = custom_math(lambda x, y: x * y, 10, 20)
print(result)