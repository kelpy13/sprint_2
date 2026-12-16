sent = input("Введите предложение: ")
for c in sent:
    if "0" <= c <= "9":
        print("Цифра")
        break
else:
    print("Цифр нет")
