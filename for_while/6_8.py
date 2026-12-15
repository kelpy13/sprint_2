n = int(input("Ведите переменную n: "))
m = int(input("Ведите переменную m: "))
sum = False
for a in range(1, n):
    for b in range(1, n):
        for c in range(1, n):
            if m == a + 3 * b + 2 * c:
                sum = True
                print(a, " + ", "3×", b, " + 2×", c, " = ", m)

if sum == False:
    print("При заданных n и m решений не существует.")
