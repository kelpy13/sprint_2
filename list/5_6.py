numb = input()
chisla = numb.split()
d = 0
for i in range(len(chisla)):
    for j in range(i + 1, len(chisla)):
        if int(chisla[i]) == int(chisla[j]):
            d += 1
print(d)
