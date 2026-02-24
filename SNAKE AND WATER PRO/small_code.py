import random
# 1 for snake
# -1 for water
# 0 for gun
computer =random.choice([-1,0,1])
youstr=input("enter the choice:")
youDict={"s":1,"w":-1,"g":0}
reverseDict={1:"snake",-1:"water",0:"gun"}
you=youDict[youstr]
print(f"you chose{reverseDict[you]}\ncomputer chose{reverseDict[computer]}")
if(computer==you):
    print("its a draw the game")
