### This is a Guessing game
## Directions: The code will generate a random number from 1-100, and the players must guess that number
# The code will give the player a hint if the numbers is too high or too low

import random


def check_answer(PlayerNumber, ComputerNumer):
    if PlayerNumber == ComputerNumer:
        print("CONGRATULATIONS\nYou have guessed the right number!\n")
    elif PlayerNumber > ComputerNumer:
        print("WRONG!!!\nNumber is too high\n")
    elif PlayerNumber < ComputerNumer:
        print("WRONG!!!\nNumber is too low\n")
        

## Main Body Code, this is where most codes will happen
while True:

    print("\n\nHi player, I have a number and you will need to guess it.\n\n")

    # Define and reset these variables evertime the loop reset
    playernumber = 0
    codenumber = random.randint(1, 100)
    number_of_Guesses = 0

    while True:
            playernumber = int(input("What number is your guess? : "))
    
            check_answer(playernumber, codenumber)

            number_of_Guesses += 1 

            if playernumber == codenumber:
                 print(f"You Guess the number in {number_of_Guesses} attempts!.") #Show the playerhow many attempts he have before he guessed it
                 break


    #Ask the player if he wants to play again
    playagain = int(input("\nDo you want to Play Again?\nType 1 if YES!\nType 0 if NO!\nAnswer:"))
    if playagain == 0:
         break

    print("\n..........\nREECALCULATING\n..........")
    