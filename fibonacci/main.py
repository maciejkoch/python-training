max = int(input("Enter a number: "))


def fibonacci(max):
    current = 1
    previous = 0
    result = []
    while current < max:
        result.append(current)
        current, previous = current + previous, current
    return result


result = fibonacci(max)
print(result)
