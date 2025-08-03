charName = input("Enter the character's name: ")
livingSpace = input("Enter the living space: ")
villainName = input("Enter the villain's name: ")
evilLand = input("Enter the evil land's name: ")


password = input("Enter the password to view the story: ")


story = print("Once upon a time, there was " + charName)
story = print("and they lived in a massive " + livingSpace)
story = print("and they lived in paradice, but there was a villain by the name of " + villainName)
story = print("and " + villainName + " ruled the evil land called " + evilLand)


if password == "PythonCoding":
    print(story)
else: print("Password incorrect")