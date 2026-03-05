import random 
computer=random.randint(1,100)
guesses=0
print("welcome to guess a number game\n you need to guess a number between 1 to 100")
if computer%2==0:
    print("hint/it is an even number")
else:
    print("its an odd number")
while guesses<6:
    user=int(input("enter your guess"))
    guesses=guesses+1
    if user==computer:
        print("wow you got it correct in",guesses,"guesses")
        break
    elif user<computer:
        print("this is too low")
    elif user>computer:
        print("this is too high")
else:
    print("you are out of attempts")
