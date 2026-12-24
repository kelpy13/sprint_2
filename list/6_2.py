numbers = [8, 9, 10, 11]
numbers.insert(1, 17)
numbers.pop(2)
numbers.append(4)  # можно через insert, также по очереди: numbers.insert(4, 4)
numbers.append(5)  # numbers.insert(5, 5)
numbers.append(6)  # numbers.insert(6, 6)
numbers.pop(0)
numb = numbers * 2
numb.insert(3, 25)
print(numb)
