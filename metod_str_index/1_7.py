text = input("Введит строку:")
sum = 0
for i in range(len(text) - 1):
    if text[i] == text[i + 1]:
        sum += 1
print(sum)
