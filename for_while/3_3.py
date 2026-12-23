m = int(input("Введите число m: "))
n = int(input("Введите число n: "))
for m in range(m, n + 1):
    if m % 17 == 0 or m % 10 == 9 or (m % 5 == 0 and m % 3 == 0):
        print(m)
