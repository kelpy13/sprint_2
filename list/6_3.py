text = input()
ls = text.split("#")
rn = int(ls[1])
for i in range(rn):
    k = input()
    clean_text = k.split("#", 1)[0].rstrip()
    print(clean_text)
