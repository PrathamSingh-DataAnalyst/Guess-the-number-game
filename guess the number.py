#guess the number
import random
def guess():
    number=random.randint(1,100)
    s=0
    print("welcome to the game friend!")
    print("i have selected a number between 1 and 100")
    while True:
        s+=1
        guess=int(input("enter your guess:"))
        if guess<number:
            print("you are too far then the number")
        elif guess>number:
            print("you are too away than the number")
        else:
            print("congratulations!you guessed the number right")
            print("u took",s,"attempts to guess the number")
guess()