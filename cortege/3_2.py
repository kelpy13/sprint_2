numb = input()
rz = [int(x) for x in numb.split()]
new = set()
for i in rz:
    if i in new:
        print("YES")
    else:
        print("NO")
    new.add(i)
