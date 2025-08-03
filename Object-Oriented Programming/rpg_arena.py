# The following program creates a battle arena for players.
class Character:
    def __init__(self, name, strength, health, defense, stamina):
        self.name = name
        self.strength = strength
        self.health = health
        self.defense = defense
        self.stamina = stamina


Knight = Character("Knight", 15, 100, 5, 85)
print(Knight.name)
print(Knight.strength)
print(Knight.health)
print(Knight.defense)
print(Knight.stamina)

class Character:
    def __init__(self, name, strength, health, defense, stamina):
        self.name = name
        self.strength = strength
        self.health = health
        self.defense = defense
        self.stamina = stamina
Assassin = Character("Assassin", 10, 110, 2, 115)
print(Assassin.name)
print(Assassin.strength)
print(Assassin.health)
print(Assassin.defense)
print(Assassin.stamina)