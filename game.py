# predict number game
import random
number=random.randint(1,30)

print("welcome to my game")
print("we plays predict a number")

guess=0
attemps=0

while guess!=number:
       guess=int(input("please🥳enter your number😎="))
       attemps=attemps+1
       if guess>number:
         print("to high!😡")
       elif guess<number:
         print("to lose!😭")
       else:
         print("congratulation😒😒") 