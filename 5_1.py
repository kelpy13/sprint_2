n = int(input("Введите число: "))
delitel = 2
while n != delitel:
    last = n % delitel
    if last == 0:
        print("Минимальный делитель: ", delitel)
        break
    delitel += 1
else:
    print("Минимальный делитель: ", n)
