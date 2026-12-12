numb = int(input("Введите оценки: "))
n = 0
while 1 <= numb <= 5:
    if numb % 5 == 0:
        n += 1
    numb = int(input("Введите оценки: "))
print(n)
