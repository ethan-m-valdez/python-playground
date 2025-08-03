print("I am the magic dice. Roll a number and that will decide your fortune.")

inpRoll = input("Type Roll to roll the dice: ")

import random
print("Rolling your fate...")
randNum = random.randint(1, 5)
print(randNum)

if randNum == 1: print("Your fate is: Tomorrow will be the unluckiest day of your life.")
if randNum == 2: print("Your fate is: Tomorrow you will lose $10")
if randNum == 3: print("Your fate is: Tomorrow will be normal")
if randNum == 4: print("Your fate is: Tomorrow you will find lots of money laying on the ground.")
if randNum == 5: print("Your fate is: Tomorrow will be the luckiest day of your life!")

