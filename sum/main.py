x = input("Enter numbers separated by spaces: ")
numbers = x.split()


def is_valid(number):
    try:
        float(number)
        return True
    except ValueError:
        return False


valid = all(is_valid(x) for x in numbers)
if not valid:
    print("Invalid input")
    exit()

total = 0
for i in numbers:
    total += float(i)
print(f"The sum of the numbers is {total}")


