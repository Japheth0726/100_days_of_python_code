print("Welcome to Treasure Island.")
print("Your Mission is to find a treasure")
choice1 = input('You\'re at a crossroad, where do you want to go? Type "left" or "right"').lower()

if choice1 == "left":
    choice2 = input('You\'ve come to a lake. There is an island in the middle of the lake. '
          'Type "wait" to wait for a boat. Type "swim" to swim across').lower()
    if choice2 == "wait":
        choice3 = input("You arrived at the island unharmed." 
              "There is a house with 3 doors. One red," 
              "One yellow and one blue."
              "Which color do you choose? ").lower()
        if choice3 == "red":
            print("It's a room full of fires. Game Over")
        elif choice3 == "yellow":
            print("Congratulations. You found the treasure Island")
        
        elif choice3 == "blue":
            print("You enter a room full of beasts. Game Over!")
        else:
            print("You dummy you entered a choice not in the option, you get eaten by skinny lions")
    else:
        print("You got attacked by an angry trout. Game Over!")   
else:    
    print("You fell in a hole. Game Over!")
