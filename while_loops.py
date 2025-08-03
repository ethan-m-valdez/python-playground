# the program uses a while loop to check if the input password is correct
guessed = False

while not guessed:
    password = input("Enter a password: ")
    if password == "PythonCoding":
        guessed = True
        print("Access granted!")
    else:
        print("Access denied, try again.")
