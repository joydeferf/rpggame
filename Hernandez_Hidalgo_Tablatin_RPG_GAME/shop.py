# shop.py

import random
import time

def buy(player, item, cost):

    if player.pesos < cost:

        print("ㄨ Not enough pesos")
        return

    player.pesos -= cost

    player.inventory.append(item)

    print(f"\n☑ PURCHASED: {item}")
    print("𖠩 Added to Inventory")

def mystery_box(player):

    print("\n Ⰶ Opening Mystery Box...")
    time.sleep(1)

    print("⚄ Rolling...")
    time.sleep(1)

    r = random.randint(1,5)

    if r == 1:

        player.inventory.append("Katana")

        print("⚔︎ You got Katana!")

    elif r == 2:

        player.inventory.append("Potion +50")

        print("❤︎ You got Potion +50")

    elif r == 3:

        player.hp += 30

        print("♥︎ +30 HP")

    elif r == 4:

        player.hp -= 20

        print(" ☠︎︎ Trap! -20 HP")

    else:

        player.pesos += 20

        print("⛀⛁ ₱20 Bonus!")

def black_market(player):

    while True:

        print("\n🕶 BLACK MARKET")

        print("[1] Katana (₱20)")
        print("[2] Revive (₱15)")
        print("[3] Mystery Box (₱5)")
        print("[0] Exit")

        c = input("> ")

        if c == "1":

            buy(player, "Katana", 20)

        elif c == "2":

            if player.revives >= 3:

                print("ㄨ Max revive reached")
                continue

            if player.pesos >= 15:

                player.pesos -= 15

                player.revives += 1

                print(f"⋆✴︎˚｡⋆ Revives: {player.revives}/3")

        elif c == "3":

            if player.pesos >= 5:

                player.pesos -= 5

                mystery_box(player)

        elif c == "0":

            break

def shop(player):

    while True:

        print("\n🛒 SHOP")
        print(f"⛀⛁ Pesos: ₱{player.pesos}")

        print("[1] Potion +20 (₱5)")
        print("[2] Potion +50 (₱10)")
        print("[3] Arrows x10 (₱3)")
        print("[4] Ammo x10 (₱5)")
        print("[5] Black Market")
        print("[0] Exit")

        c = input("> ")

        if c == "1":

            buy(player, "Potion +20", 5)

        elif c == "2":

            buy(player, "Potion +50", 10)

        elif c == "3":

            buy(player, "Arrows x10", 3)

        elif c == "4":

            buy(player, "Ammo x10", 5)

        elif c == "5":

            black_market(player)

        elif c == "0":

            break