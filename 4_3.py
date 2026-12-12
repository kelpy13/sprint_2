total = 0
word = input("Введите слово: ")
while word != "стоп" and word != "хватит" and word != "достаточно":
    word = input()
    total += 1
print(total)
