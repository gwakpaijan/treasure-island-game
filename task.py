print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
print("You reach an Island ,Standing at the beach with ocean behind you and a dense forest ahead of you?")
path = input("What will you do? Walk on beach or enter the forest\nType 'walk' to walk on beach and 'enter' to enter the forest\n").lower()
if path == "enter":
    print("You entered the forest and got attacked by a wolf and died!\n Game over")
    exit()
elif path == "walk":
    print("You found a torch,knife")
else:
    print("Wrong Response")

print("You collected all materials,now you have again a choice,continue on beach or enter forest")
path1 = input("What will you do? Walk on beach or enter the forest\n Type 'walk' to walk on the beach or 'enter' to enter the forest\n").lower()
if path1 == "walk":
    print("You fell in the big hole and died\n Game over")
    exit()
elif path1 == "enter":
    print("You entered the forest and got attacked by a wolf")
else:
    print("Wrong Response")

print("You can either fight the wolf or run")
path2 = input("What will you do? Type 'fight' to fight the wolf or 'run' to runaway \n").lower()
if path2 == "run":
    print("While running you are bitten by the Snake and died\n Game over")
    exit()
elif path2 == "fight" :
    print("You Kill the wolf")
else:
    print("Wrong Response")

print("After killing the wolf you see two path,\n one dark road and one open land")
path3 = input("Choose where to go\n Type 'road' to enter the dark road or 'open' to enter the open land\n").lower()
if path3 == "open" or path3 == "Open":
    print("You enter the open land but its not normal it was trap set by the Pirates \n YOu fall in the trap filled with spikes and die instantly.\n Game over")
    exit()
elif path3 == "road" :
    print("You turn on the torch and start walking and you see a light far way coming from the old worn down house")
else:
    print("Type Correct Response")

print("You see the hut and again you have to decide enter the hut or keep walking")
path4 = input("What will you do?\n Type 'enter' to enter the hut or 'walk' to keep walking\n").lower()
if path4 == "walk":
    print("You keep walking and suddenly Torch dies and you fall from the hill and die\n Game over")
    exit()
elif path4 == "enter":
    print("You see a large door with riddle written on it")
else:
    print("Type Correct Response")

print("The Riddle is \n I speak without a mouth and hear without ears. I have no body, but I come alive with wind. What am I?")
path5 = input("Give correct answer and Get the Treasure. Give wrong and die\n").lower()
if path5 =="echo":
    print("The door opens and there lies the pirate treasure \n You got the Treasure\n You won!!!!")
else:
    print("wrong answer \n Arrows starts coming at you from all directions piericng your body and you Die\n Game over")