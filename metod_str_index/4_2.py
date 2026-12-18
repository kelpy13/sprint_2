nick = input("Введите ник: ")
if (
    nick[0] == "@"
    and 5 <= len(nick) <= 15
    and nick[1:] == nick[1:].lower()
    and nick[1:].isalnum()
):
    print("Correct")
else:
    print("Incorrect")
