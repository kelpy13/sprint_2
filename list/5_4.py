ping = input().split(".")
for i in range(len(ping)):
    ping[i] = int(ping[i])
    if not 0 <= ping[i] <= 255:
        print("НЕТ")
        break
else:
    print("ДА")
