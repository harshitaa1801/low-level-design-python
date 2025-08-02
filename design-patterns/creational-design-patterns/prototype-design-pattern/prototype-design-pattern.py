# ✅ Step 1: Prototype Interface

import copy

class GameCharacter:
    def clone(self):
        return copy.deepcopy(self)

    def display(self):
        raise NotImplementedError


# ✅ Step 2: Concrete Prototypes
class Warrior(GameCharacter):
    def __init__(self):
        self.name = "Warrior"
        self.health = 150
        self.power = 80
        self.weapon = "Sword"
        self.armor = "Heavy"

    def display(self):
        print(f"[{self.name}] HP: {self.health}, Power: {self.power}, Weapon: {self.weapon}, Armor: {self.armor}")

class Archer(GameCharacter):
    def __init__(self):
        self.name = "Archer"
        self.health = 100
        self.power = 60
        self.weapon = "Bow"
        self.armor = "Light"

    def display(self):
        print(f"[{self.name}] HP: {self.health}, Power: {self.power}, Weapon: {self.weapon}, Armor: {self.armor}")


# ✅ Step 3: Prototype Registry
class CharacterRegistry:
    characters = {
        "warrior": Warrior(),
        "archer": Archer()
    }

    @staticmethod
    def get_character(type_):
        return CharacterRegistry.characters[type_].clone()


# ✅ Step 4: Client Usage
if __name__ == "__main__":
    # Clone and customize warrior
    warrior1 = CharacterRegistry.get_character("warrior")
    warrior1.name = "Warrior - Elite"
    warrior1.weapon = "Flaming Sword"
    warrior1.display()

    # Clone another warrior
    warrior2 = CharacterRegistry.get_character("warrior")
    warrior2.name = "Warrior - Rookie"
    warrior2.armor = "Medium"
    warrior2.display()

    # Clone archer
    archer1 = CharacterRegistry.get_character("archer")
    archer1.name = "Archer - Scout"
    archer1.weapon = "Crossbow"
    archer1.display()


'''
🧠 What This Shows
The registry stores base prototypes for each character type.

Each call to get_character(type_) returns a deep copy.

You can then customize the clone without affecting the original.

This allows rapid spawning of characters in a game with minimal setup.
'''