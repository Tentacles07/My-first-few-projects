import random
name=input("Enter your name:")
points=int(input("Enter how many points you want to play:"))
list=["s","w","g"]
cp=0
cu=0
while(cp<points and cu<points):

    print("~"*150)
    print("pick one s , w , g")
    print(f"your points = {cu}\ncomputer's point= {cp}")
    co=input("Enter your choise:")
    c=random.choice(list)
    print(f"you chose  {co}")
    print(f"comuter chose  {c}")

    if (c==co):
        print("\ndraw")

    else:
      if (c=='s' and co=='w'):
         print("\nYOU LOSE!")
         cp+=1
      elif (c=='s' and co=='g'):
         print("\nYOU WON!")
         cu+=1
      elif (c=='w' and co=='s'):
         print("\nYOU WON!")
         cu+=1
      elif (c=='w' and co=='g'):
         print("\nYOU LOSE!")
         cp+=1
      elif (c=='g' and co=='s'):
         print("\nYOU LOSE!")
         cp+=1
      elif (c=='g' and co=='w'):
         print("\nYOU WON!")
         cu+=1
      else:
         print("Enter the correct option")


print("*"*150)
if (cu>cp):
   print(f"{name} won! with {cu} points\n")
else:
   print(f"computer won! with {cp} points\n")






   ''''
   alternate code

   import random

# 1 for snake
# -1 for water 
# 0 for gun

name=input("Enter your name:")


points=int(input("Enter how many points you want to play:"))


cp=0
cu=0
while(cp<points and cu<points):
  youstr = input("Enter your choice: ")
  computer = random.choice([-1, 0, 1])
  youDict = {"s": 1, "w": -1, "g": 0}
  reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}
  you = youDict[youstr]
  print(f"You chose {reverseDict[you]}\nComputer chose {reverseDict[computer]}")
  
  if(computer == you):
      print("Its a draw")
  
  else:
      if(computer ==-1 and you == 1): 
          print("You win!")
          cu+=1
  
      elif(computer ==-1 and you == 0):
          print("You Lose!")
          cp+=1
  
      elif(computer == 1 and you == -1):
          print("You lose!")
          cp+=1
  
      elif(computer ==1 and you == 0):
          print("You Win!")
          cu+=1
  
      elif(computer ==0 and you == -1):
          print("You Win!")
          cu+=1
  
      elif(computer == 0 and you == 1):
          print("You Lose!")
          cp+=1
  
      else:
          print("Something went wrong!")

print(f"player points {cu}\ncomputer's points {cp}")

if (cu>cp):
   print(f"\n{name} won! with {cu} points\n")
else:
   print(f"\ncomputer won! with {cp} points\n")

   '''