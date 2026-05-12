# =========================
# character.py
# =========================

from abc import ABC, abstractmethod


class Character(ABC):

    def __init__(self, name, hp, damage):
        self._name = name
        self._hp = hp
        self.damage = damage

    @property
    def name(self):
        return self._name

    @property
    def hp(self):
        return self._hp

    @hp.setter
    def hp(self, value):
        self._hp = max(0, value)

    def is_alive(self):
        return self._hp > 0

    @abstractmethod
    def attack(self, target):
        pass