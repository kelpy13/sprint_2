words = input().split()
numbers = []
for i in range(len(words)):
    numbers.append(int(words[i]))
i_min = numbers.index(min(numbers))
i_max = numbers.index(max(numbers))

numbers[i_min], numbers[i_max] = numbers[i_max], numbers[i_min]

print(*numbers)
