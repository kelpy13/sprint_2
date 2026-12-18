n = int(input("Введите число комменатриев n:"))
for i in range(1, n + 1):
    comm = input()
    if comm.isspace() == True or comm == "":
        print(str(i) + ":", "COMMENT SHOULD BE DELETED")
    else:
        print(str(i) + ":", comm)
