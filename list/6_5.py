words = input().split()
numbers = []
for i in range(len(words)):
    numbers.append(int(words[i]))
numbers.sort()
print(*numbers)
numbers.sort(reverse=True)
print(*numbers)
