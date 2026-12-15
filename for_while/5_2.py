n = int(input("Введите число: "))
for n in range(0, n + 1):
    if 5 <= n <= 9 or 17 <= n <= 37 or 78 <= n <= 87:
        continue
    print(n)
