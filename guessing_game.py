guessedNum = input("Guess a number: ")

import random
randNum = random.randint(1, 100)
print(randNum)

if not randNum < guessedNum == True: print("The number you guessed is lower than the random number.")