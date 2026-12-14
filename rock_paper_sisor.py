import random
l = {0:"rock", 1:"paper", 2:"sisor"}
name = input("Enter player name:")
cpoints = 0
upoints = 0
rounds = int(input("Enter how many rounds you wnat to play:"))
prounds = 0

while (prounds<=rounds):
    print("[rock = 0 , paper = 1 , sisor = 2]")
    user = int(input("you choose:"))
    computer = random.randint(0 ,2)
    if (user >2):
        print("wrong input")
        print("*"*150)
        continue
    else:
      print(f"you chose [{l[user]}]")
      print(f"computer chose [{l[computer]}]")

    
    if (user == computer):
        print("~Draw")
        prounds +=1
        cpoints +=1
        upoints +=1
        print("*"*150)

    elif ( (user == 0 and computer == 2) or (user == 1 and computer ==0) or (user ==2 and computer ==1)):
        print("~YOU WON!")
        upoints +=1
        prounds +=1
        print("*"*150)
        
    else:
        print("~YOU LOOSE!")
        cpoints +=1
        prounds +=1
        print("*"*150)

#sorecard
print("-"*150)
print(f"{name} points are [{upoints}]")
print(f"computer points [{cpoints}]")
print("-"*150)

if (upoints == cpoints):
    print("DRAW!")

elif (upoints > cpoints):
    print("YOU WON!")
    print("~"*150)
    with open("hi_score.txt") as f:
     hiscore = f.read()
     hiscore = int(hiscore)

    if (upoints == hiscore):
      print("you just miss one point from highscore\nbetter luck next time.")

    elif(upoints > hiscore):
      print("Yay you just beat the hisocre!!")
      print(f"previous hiscore [{hiscore}] new hiscore[{upoints}]")
      with open("hi_score.txt", "w") as f:
        f.write(str(upoints))

    elif (hiscore > upoints):
      print(f"Better luck next time\n hiscore is [{hiscore}]")

    else:
      print("something went wrong!")


elif(cpoints > upoints):
    print("YOU LOOSE!")

else:
    print("something went wrong!")

