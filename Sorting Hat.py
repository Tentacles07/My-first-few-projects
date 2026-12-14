q1 = int(input('''Do you like Dawn or Dusk?
    1) Dawn
    2) Dusk
    Enter the number fornt of your answer:'''))

q2 = int(input(''' When I am dead, I want people to remember me as:
    1) The Good
    2) The Great
    3) The Wise
    4) The Bold
    Enter the number fornt of your answer:'''))

q3 = int(input('''Which kind of instrument most pleases your ear?
    1) The violin
    2) The trumpet
    3) The piano
    4) The drum
    Enter the number fornt of your answer:'''))

gr = 0
ra = 0
hu = 0
sl= 0

if q1 ==1:
    gr +=1
    ra +=1
elif q1 ==2:
    hu +=1
    sl+=1
else:
    print("Wrong input!!")

if q2 ==1:
    hu +=2
elif q2 == 2:
    sl+=2
elif q2 == 3:
    ra +=2
elif q2 == 4:
    gr +=2
else:
    print("Wrong input!!")

if q3 ==1:
    sl+=4
elif q3 ==2:
    hu +=4
elif q3 ==3:
     ra +=4
elif q3 ==4:
    gr +=4
else:
    print("Wrong input!!")

# print(gr,ra,hu,sl) #this statemat is just for testing pursose

if gr>ra and gr>hu and gr>sl:
    print("your house is Gryffindor")
elif ra>gr and ra>hu and ra>sl:
    print("your house is Ravenclaw")
elif hu>gr and hu>ra and hu>sl:
    print("your house is Hufflepuff")
elif sl>gr and sl>ra and sl>hu:
    print("your house is Slytherin")
else:
    print("you are MF!!!!")
# this my original logic 

#alternate method

# highest_score = max(gr, ra, hu, sl)
# if highest_score == gr:
#     print("Gryffindor")
# elif highest_score == ra:
#     print("Ravenclaw")
# elif highest_score == hu:
#     print("Hufflepuff")
# elif highest_score == sl:
#     print("Slytherin")