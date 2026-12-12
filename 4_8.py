m = 0
price = int(input("Цена услуг Ведьмака: "))
while price > 0:
    if price >= 25:
        price -= 25
    elif price >= 10:
        price -= 10
    elif price >= 5:
        price -= 5
    else:
        price -= 1
    m += 1
print(m)
