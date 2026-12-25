text = input()
low = text.lower()
for c in ".,;:-?!":
    low = low.replace(c, "")
print(len(set(low.split())))
