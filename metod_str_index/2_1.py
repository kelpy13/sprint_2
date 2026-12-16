text = input("Введите слово: ")
if text[0::1] == text[::-1]:
    print("YES")
else:
    print("NO")
