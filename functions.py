# dice simulator using a function
import random


def random_number():
    print("Rolling the dice!")
    randNum = random.randint(1, 6)
    return randNum

a_number = random_number()
print(a_number)



