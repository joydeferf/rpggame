# combat.py

from inventory import open_inventory

def switch_weapon(player):

    print("\n ⇄  SWITCH WEAPON")

    print("[1] Sword")
    print("[2] Gun")
    print("[3] Archery")

    if "Katana" in player.inventory:
        print("[4] Katana")

    choice = input("> ")

    if choice == "1":

        player.weapon = "sword"

        print("+=={:::::::::::::::::> Weapon changed to SWORD!")

    elif choice == "2":

        player.weapon = "gun"

        print("▄︻芫═─── Weapon changed to GUN!")

    elif choice == "3":

        player.weapon = "archery"

        print("જ⁀➴ Weapon changed to ARCHERY!")

    elif choice == "4" and "Katana" in player.inventory:

        player.weapon = "katana"

        print("ーノニニニニニフ Weapon changed to KATANA!")

    else:

        print("メ Invalid choice")

def use_skill(player, enemy):

    if not player.skills:

        print("メ No skills unlocked")
        return

    print("\nꗃ SKILLS")

    for i, skill in enumerate(player.skills, start=1):
        print(f"[{i}] {skill}")

    c = input("> ")

    try:

        skill = player.skills[int(c)-1]

        if skill == "Rage Strike":

            enemy.hp -= 25

            print("✴︎ Rage Strike dealt 25 damage!")

        elif skill == "Speed Reflex":

            print("⚡ Speed Reflex activated!")

        elif skill == "Critical Slash":

            enemy.hp -= 40

            print(" 𓆩☠︎︎𓆪 Critical Slash dealt 40 damage!")

        elif skill == "Ultimate Corruption Breaker":

            enemy.hp -= 80

            print("♛ Ultimate Corruption Breaker dealt 80 damage!")

    except:

        print("メ Invalid")

def fight(player, enemy):

    print(f"\n ⚔︎ {enemy.name} appeared!")

    while player.hp > 0 and enemy.hp > 0:

        print("\n====================")
        print(f"❤︎ Player HP: {player.hp}")
        print(f"×̷̷͜×̷ Enemy HP: {enemy.hp}")
        print(f"✮ Level: {player.level}")
        print(f"✦ EXP: {player.exp}/{player.level * 20}")
        print(f"₱ Pesos: ₱{player.pesos}")

        if player.weapon == "gun":
            print(f"⌐╦ᡁ᠊╾━ Remaining Ammo: {player.ammo}")

        elif player.weapon == "archery":
            print(f" ➶ Remaining Arrows: {player.arrows}")

        print(f" ▬ι𓆃  Current Weapon: {player.weapon}")

        print("====================")

        print("[1] Attack")
        print("[2] Inventory")
        print("[3] Skills")
        print("[4] Switch Weapon")

        choice = input("> ")

        if choice == "1":

            player.attack(enemy)

        elif choice == "2":

            open_inventory(player)

        elif choice == "3":

            use_skill(player, enemy)

        elif choice == "4":

            switch_weapon(player)

        if enemy.hp <= 0:

            print(f"\n ✔ Defeated {enemy.name}!")

            reward = enemy.pesos + 5

            player.pesos += reward

            print(f"⛀⛁ Earned ₱{reward}")

            player.gain_exp()

            return True

        enemy.attack(player)

        if player.hp <= 0 and player.revives > 0:

            player.revives -= 1

            player.hp = 100

            print(" ⋆✴︎˚｡⋆ Revive Used!")
            print(" ♥︎ HP Restored to 100!")

    return False