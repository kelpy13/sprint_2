text = input("Введите текст: ")
print(text[2])
print(text[-2])
print(text[:5])
print(text[:-2])

for i in range(len(text)):
    if i % 2 == 0:
        print(text[i], end="")
print()
for y in range(len(text)):
    if y % 2 != 0:
        print(text[y], end="")
print()
print(text[::-1])
print(text[::-2])
