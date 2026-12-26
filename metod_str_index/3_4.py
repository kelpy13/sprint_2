text = input("Введите текст: ")
l = 0
for i in range(len(text)):
    if text[i] != text.upper()[i]:
        l += 1
print(l)
