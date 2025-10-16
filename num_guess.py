#project-3c

# Author: Gabriel Venegas
# GitHub username: GVenegas1
# Date: 10/18/2025
# Description:One player sets a target integer and another player \n
# tries to guess it. Giving feed back after each guess, if the guess \n
# was too high or too low. Once player reaches target, it counts the  \n
# number of guesses it took

#Ask player_1 to enter target integer
target = int(input("Enter the integer for the player to guess.\n"))

#start the counter for the number of guesses
tries = 0

#starts loop until target is reached correctly
while True:
    #Promps player_2 for a guess
    guess = int(input("Enter your guess.\n"
                      if tries == 0
                      else "Too high - try again:\n"
                      if guess > target
                      else "Too low - try again:\n"))
    #number of guesses increment
    tries += 1

    #checks if guess is correct
    if guess == target:
        # success message with correct 'try/ies'
        print("You guessed it in", tries, ('try.'
              if tries == 1
              else 'tries.'))
        #exit loop when target is reached
        break