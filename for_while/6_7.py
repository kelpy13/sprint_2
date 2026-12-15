n = int(input("Введите число n: "))
z = 1
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(z, end=" ")
        z += 1
    print()
