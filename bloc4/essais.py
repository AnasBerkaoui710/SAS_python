# def double(x):
#     return x * 2

# assert double(0) == 0
# assert double(4) == 8
# assert double(-1) == -2
# print("tout va bien")


def mention_note(note):
    if note<0 or note>20:
        print("Error, note must be in [0-20]")
    elif note>=18:
        print("Excelent")
    elif note>=16:
        print("Bien")
    elif note>=14:
        print("Assez-bien")
    elif note>=10:
        print("Passable")
    else:
        print("Non admis")

mention_note(17)