today = int(input("Введите текущий день: "))
weight = float(input("Введите текущий вес: "))
target = 100 - (today * 0.2)
if target >= weight:
    print("Все идет по плану")
    print(f"#{today} ДЕНЬ: ТЕКУЩИЙ ВЕС = {weight} кг, ЦЕЛЬ по ВЕСУ = {target} кг ")
else:
    print("Что-то пошло не так")
    print(f"#{today} ДЕНЬ: ТЕКУЩИЙ ВЕС = {weight} кг, ЦЕЛЬ по ВЕСУ = {target} кг ")
