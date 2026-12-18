number = input("Введите номер автомобиля: ")
text = "АВЕКМНОРСТУХ"
if (
    9 <= len(number) <= 10
    and number[0] in text
    and number[1:4].isdigit()
    and number[4] in text
    and number[5] in text
    and number[6] == "_"
    and (
        (len(number) == 9 and number[7:9].isdigit())
        or (len(number) == 10 and number[7:10].isdigit())
    )
):
    print("YES")
else:
    print("NO")
