# enemy.py

import random

class Enemy:

    def __init__(self, name, hp, damage, pesos):

        self.name = name
        self.hp = hp
        self.damage = damage
        self.pesos = pesos

    def attack(self, player):

        damage = random.randint(self.damage-2, self.damage+2)

        player.hp -= damage

        print(f" ✸ {self.name} dealt {damage} damage!")