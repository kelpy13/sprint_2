numbers = [1, 78, 23, -65, 99, 9089, 34, -32, 0, -67, 1, 11, 111]
d = 0

for i in range(len(numbers)):
    kv = numbers[i] * numbers[i]
    d += kv
print(d)
