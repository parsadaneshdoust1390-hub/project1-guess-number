print("#the number guess game, can you do this challenge ?")
while True:
    import random
    COM = random.randint(1, 11)
    QUEST = int(input("gave us an number between 1 to 10: "))
    if QUEST > COM:
        print("the number you have choose is:", QUEST,
              "and the chosen number by computer is:", COM, "you are wrong", "and the number you have chosen is bigger")
    elif QUEST < COM:
        print("the number you have choose is:", QUEST,
              "and the chosen number by computer is:", COM, "you are wrong", "and the number you have chosen is smaller")
    else:
        print("you are correct, bravo!")
        break
# well we say that (import random and COM and QUEST) that are written
# under (while true): shows us if (if or elif) were wrong
# then (COM and QUEST and print) should happen
# if (else) happened ("you are correct bravo") will print
# and break means that the loop will stop.
