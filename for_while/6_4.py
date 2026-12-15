n = int(input("Введите число n: "))
for i in range(1, n + 1):
    for j in range(i):
        print(i, end="")
    print()
