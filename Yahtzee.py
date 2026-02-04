#┌ ─ ┐ │ └ ┘  ●
import random

dice_art = {
    "1": ("┌─────────┐", 
          "│         │", 
          "│    ●    │", 
          "│         │", 
          "└─────────┘"),
    "2": ("┌─────────┐", 
          "│  ●      │", 
          "│         │", 
          "│      ●  │", 
          "└─────────┘"),
    "3": ("┌─────────┐", 
          "│  ●      │", 
          "│    ●    │", 
          "│      ●  │", 
          "└─────────┘"),
    "4": ("┌─────────┐", 
          "│  ●   ●  │", 
          "│         │", 
          "│  ●   ●  │", 
          "└─────────┘"),  
    "5": ("┌─────────┐", 
          "│  ●   ●  │", 
          "│    ●    │", 
          "│  ●   ●  │", 
          "└─────────┘"),
    "6": ("┌─────────┐", 
          "│  ●   ●  │", 
          "│  ●   ●  │", 
          "│  ●   ●  │", 
          "└─────────┘")
}

def roll_dice():
    for x in range(len(user_roll)):
        roll = random.randint(1,6)
        user_roll[x] = str(roll)


def choose_which_dice():
    keep = "none"
    while keep.upper() != "Q":
        keep = input("What die do you want to keep (type one at a time and type Q when you're done)")
        if keep in user_roll:
            user_roll.remove(keep)
            user_keep.append(keep)
        elif keep.upper() == "Q":
            pass
        else:
            print ("Dice not rolled, choose again")

def show_dice():
    for x in range(5):
        for roll in user_roll:
            print (dice_art.get(roll)[x], end = "")
        print()

def retract_dice():
    retract = None
    while True:
        retract = input("Would you like to retract any dice from your kept dice? ( 1 at a time type q to quit) ")
        if retract in user_keep:
            user_keep.remove(retract)
            user_roll.append(retract)
        elif len(user_keep ) == 0:
            break
        elif retract.upper() == "Q":
            break
        else:
            print ("You don't have that die, choose again")

def show_keeps():
    for x in range(5):
        for kept in user_keep:
            print(dice_art.get(kept)[x], end="")
        print()
user_roll = []     # rolls 5 dice 
user_keep = []     # List I will use to keep track of the dice the user ends up with after 3 rolls

still_playing = True
while still_playing:
    while len(user_roll)<5:
        roll = random.randint(1,6)
        user_roll.append(str(roll))
    print(user_roll)


    print("FIRST ROLL")
    show_dice()
    choose_which_dice()

    if len(user_roll) == 0:
        still_playing = False

    print ("SECOND ROLL")
    roll_dice()
    show_dice()
    print("YOUR CURRENT DICE")
    show_keeps()
    choose_which_dice()
    retract_dice()

    if len(user_roll) == 0:
        still_playing = False

    print ("THIRD ROLL")
    roll_dice()
    show_dice()
    for whatsleft in user_roll:
        user_keep.append(whatsleft)
    still_playing = False

print("FINAL DICE")
for x in range(5):
    for dice in user_keep:
        print(dice_art.get(dice)[x], end ="")
    print()
#print (f"The sum of your dice is {sum(user_keep)}")
