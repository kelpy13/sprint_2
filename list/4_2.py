n = int(input())
otric = []
nol = []
polozh = []
for i in range(0, n):
    k = int(input())
    if k < 0:
        otric.append(k)
    elif k == 0:
        nol.append(k)
    elif k > 0:
        polozh.append(k)
print()
print(*otric, sep="\n")
print(*nol, sep="\n")
print(*polozh, sep="\n")
