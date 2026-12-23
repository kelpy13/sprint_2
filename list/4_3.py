n = int(input())
text = []
for i in range(n):
    k = input()
    if k not in text:
        text.append(k)
print()
print(*text, sep="\n")
