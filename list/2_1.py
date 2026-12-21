numbers = [2, 0, 2, 5]
letters = ["a", "b"]
print(len(numbers) + len(letters))
# Ответ 6

numbers = [2, 0, 2, 5]
print(5 in numbers)
print(20 not in numbers)
# Проверка по булевым значениям, оба значения True

numbers = [2, 0, 2, 5]
print("2" in numbers)
# Будет false, потому что '2' это строка, а не число

browsers = ["Firefox", "Chrome", "Safari", "Yandex"]
print(browsers[3] + " + " + browsers[1])
# Yandex + Chrome

# browsers = ["Firefox", "Chrome", "Safari", "Yandex"]
# print(browsers[4])
# Ошибка, потому что нет такого значения индекса

vegetables = ["свекла", "лук", "морковь", "капуста"]
vegetables[1] = "перец"
print(vegetables)
# свекла перец морковь капуста

# friends = ["Chandler", "Ross", "Phoebe", "Rachel"]
# friends[4] = "Emily"
# print(friends)
# будет ошибка, мы не можем изменить не существующий индекс, для добавления нового надо использовать .append

browsers = ["Firefox", "Chrome", "Safari", "Yandex"]
print(browsers[2:4] + browsers[3:] + browsers[:1])
# ['Safari', 'Yandex', 'Yandex', 'Firefox']

subjects = ["physics", "social science", "physical education", "geography"]
print(subjects[1])
print(subjects[3:4])
# social science
# ['geography']

browsers = ["Firefox", "Chrome", "Safari", "Yandex"]
browsers[1:3] = ["Opera", "Edge"]
print(browsers)
# ['Firefox', 'Opera', 'Edge', 'Yandex']

browsers = ["Firefox", "Chrome", "Safari", "Yandex"]
print(browsers[1][-3] + browsers[2][2])
# of

numbers = [1, 2]
new_numbers = numbers * 2 + [5, 6] + numbers
print(new_numbers)
# [1,2,1,2,5,6,1,2]

numbers = [1, 2, -4, 7]
print(min(numbers) + max(numbers))
# 3

numbers = [3, 1, 4, 1, 5]
numbers[0] = 10
numbers[4] = 3
numbers[-1] = 9
print(numbers)
# [10, 1, 4, 1, 9]

# s = "31415"
# s[0] = "10"
# s[-1] = "9"
# print(s)
# Ошибка, строки нельзя менять.

primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]
print(primes[17])

primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]
print(primes[-1])

numbers = [12.5, 3.1415, 2.718, 9.8, 1.414, 1.1618, 1.324]
print(min(numbers) + max(numbers))

evens = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
print(sum(evens) / len(evens))
