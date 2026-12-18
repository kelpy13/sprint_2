text = input("Введите текст: ")
for i in range(len(text)):
    if text[i] != text.upper()[i]:
        i += 1
print(i)
