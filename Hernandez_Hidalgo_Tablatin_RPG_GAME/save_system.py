# save_system.py

import json
import os

SAVE_FILE = "save.json"

def save_game(player, enemy_index):

    data = {

        "name": player.name,
        "hp": player.hp,
        "level": player.level,
        "exp": player.exp,
        "pesos": player.pesos,
        "weapon": player.weapon,

        "inventory": player.inventory,

        "ammo": player.ammo,
        "arrows": player.arrows,

        "skills": player.skills,

        "revives": player.revives,

        "enemy_index": enemy_index
    }

    with open(SAVE_FILE, "w") as file:

        json.dump(data, file)

    print("\n💾 Game Saved!")

def load_game():

    if not os.path.exists(SAVE_FILE):
        return None

    with open(SAVE_FILE, "r") as file:

        data = json.load(file)

    return data