# player.py

import random

class Player:

    def __init__(self, name):

        self.name = name

        self.hp = 100
        self.level = 1
        self.exp = 0

        self.pesos = 0

        self.weapon = "sword"

        self.inventory = []

        self.arrows = 5
        self.ammo = 5

        self.skills = []

        self.revives = 0

    def attack(self, enemy):

        if self.weapon == "sword":

            damage = random.randint(5,10)

        elif self.weapon == "gun":

            if self.ammo <= 0:
                print("𓏵 No ammo!")
                return

            self.ammo -= 1

            print(f" ̸/̸̅̅ ̆̅ ̅̅ ̅̅ Ammo Left: {self.ammo}")

            if random.randint(1,100) <= 25:
                print("𓏵 Missed Shot!")
                return

            damage = random.randint(10,18)

        elif self.weapon == "archery":

            if self.arrows <= 0:
                print("𓏵 No arrows!")
                return

            self.arrows -= 1

            print(f"➶ Arrows Left: {self.arrows}")

            if random.randint(1,100) <= 20:
                print("𓏵 Arrow Missed!")
                return

            damage = random.randint(18,30)

        elif self.weapon == "katana":

            damage = random.randint(20,35)

        enemy.hp -= damage

        print(f"⚔︎ {self.name} dealt {damage} damage!")

    def gain_exp(self):

        self.exp += 10

        print(f"✧˖° EXP Gained! Current EXP: {self.exp}")

        if self.exp >= self.level * 20:

            self.level += 1

            self.hp += 20

            print(f"\n✷ LEVEL UP! LEVEL {self.level}")

            self.unlock_skill()

    def unlock_skill(self):

        if self.level == 2:
            self.skills.append("Rage Strike")

        elif self.level == 3:
            self.skills.append("Speed Reflex")

        elif self.level == 4:
            self.skills.append("Critical Slash")

        elif self.level == 5:
            self.skills.append("Ultimate Corruption Breaker")

        print(f"ꗃ Skills: {self.skills}")