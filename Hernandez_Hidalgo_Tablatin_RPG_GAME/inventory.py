# inventory.py

def open_inventory(player):

    while True:

        print("\n🎒 INVENTORY")

        if not player.inventory:
            print("Inventory Empty")
            return

        for i, item in enumerate(player.inventory, start=1):
            print(f"[{i}] {item}")

        print("[0] Exit")

        choice = input("> ")

        if choice == "0":
            break

        try:

            item = player.inventory[int(choice)-1]

            if item == "Potion +20":

                player.hp += 20

                print("♥︎ +20 HP")

                player.inventory.remove(item)

            elif item == "Potion +50":

                player.hp += 50

                print("♥︎ +50 HP")

                player.inventory.remove(item)

            elif item == "Arrows x10":

                player.arrows += 10

                print("➶ +10 Arrows")

                player.inventory.remove(item)

            elif item == "Ammo x10":

                player.ammo += 10

                print(" ̸/̸̅̅ ̆̅ ̅̅ ̅̅ +10 Ammo")

                player.inventory.remove(item)

            elif item == "Katana":

                player.weapon = "katana"

                print("⚔︎ Katana Equipped!")

        except:

            print("メ Invalid Choice")