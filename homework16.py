class Character:
    def __init__(self, name, health, damage):
        self.name=name
        self.health=health
        self.damage=damage

    def attack(self):
        print(f"{self.name} атакує!")


class Warrior(Character):
    def attack(self):
        print(f"{self.name} атакує мечем і наносить {self.damage} шкоди!")


class Mage(Character):
    def attack(self):
        print(f"{self.name} запускає вогняну кулю і наносить {self.damage} шкоди!")


class Archer(Character):
    def attack(self):
        print(f"{self.name} стріляє стрілами і наносить {self.damage} шкоди!")



w=Warrior("Tanjiro", 100, 15)
m=Mage("Leshrac", 80, 20)
a=Archer("Robin", 90, 12)

w.attack()
m.attack()
a.attack()