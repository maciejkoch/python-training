numbers = []
while True:
    x = input("Enter a number: ")
    if x == "ok":
        break
    else:
        numbers.append(int(x))
    
even = [x for x in numbers if x % 2 == 0]
print(even)