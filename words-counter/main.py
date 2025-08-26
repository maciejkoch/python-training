words = ['apple', 'apple', 'apple', 'cherry', 'cherry', 'cherry', 'banana']
result = {}

for word in words:
    result[word] = result.get(word, 0) + 1

print(result)   