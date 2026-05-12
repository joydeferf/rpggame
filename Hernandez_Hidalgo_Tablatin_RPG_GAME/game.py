# game.py

import time

from player import Player
from enemy import Enemy
from combat import fight
from shop import shop

from save_system import save_game, load_game


class Game:

    def __init__(self):

        self.player = None

        self.enemies = [

            Enemy("Tanod Toni", 20, 2, 10),
            Enemy("SK Member Jose", 30, 3, 15),
            Enemy("Kapitan Mandy", 50, 5, 20),

            Enemy("Counselor Rico", 60, 7, 30),
            Enemy("Vice Mayor Luna", 70, 10, 40),
            Enemy("Mayor Castillo", 80, 12, 50),
            Enemy("Governor Reyes", 87, 15, 60),

            Enemy("Senator Ezkidero", 95, 20, 80),
            Enemy("President VBM", 300, 30, 150)
        ]

    # =============================
    # SMOOTH TEXT EFFECT
    # =============================

    def type_text(self, text, speed=0.03):

        for char in text:

            print(char, end="", flush=True)
            time.sleep(speed)

        print()

    # =============================
    # GAME INTRO
    # =============================

    def intro(self):

        print('''\n      
                         ____  _   _    _    ____   _____        ______     ___  _____ 
                        / ___|| | | |  / \  |  _ \ / _ \ \      / / ___|   / _ \|  ___|
                        \___ \| |_| | / _ \ | | | | | | \ \ /\ / /\___ \  | | | | |_   
                         ___) |  _  |/ ___ \| |_| | |_| |\ V  V /  ___) | | |_| |  _|  
                        |____/|_|_|_/_/_  \_\____/ \___/__\_/\_/ _|____/  _\___/|_|    
                         / ___/ _ \|  _ \|  _ \| | | |  _ \_   _|_ _/ _ \| \ | |       
                        | |  | | | | |_) | |_) | | | | |_) || |  | | | | |  \| |       
                        | |__| |_| |  _ <|  _ <| |_| |  __/ | |  | | |_| | |\  |       
                         \____\___/|_| \_\_| \_\\___/ |_|    |_| |___\___/|_| \_|     \n''')
        time.sleep(1)

        self.type_text(" 🕮 STORY\n", 0.05)
        time.sleep(1)

        self.type_text(
            "It started in the barangay hall, small favors for friends and family.",
            0.03
        )
        time.sleep(1)

        self.type_text(
            "People thought it was harmless at first.\n",
            0.03
        )
        time.sleep(1)

        self.type_text(
            "Then it spread to the city hall.",
            0.03
        )
        time.sleep(1)

        self.type_text(
            "Officials started awarding contracts to their friends.",
            0.03
        )
        time.sleep(1)

        self.type_text(
            "Some money for projects disappeared.",
            0.03
        )
        time.sleep(1)

        self.type_text(
            "Things began to feel wrong.\n",
            0.03
        )
        time.sleep(1)

        self.type_text(
            "Eventually, corruption reached Malacañang Palace.",
            0.03
        )
        time.sleep(1)

        self.type_text(
            "Leaders made decisions for their own benefit instead of serving the people.\n",
            0.03
        )
        time.sleep(1)

        self.type_text(
            "What started as small corruption slowly became a disease that affected the whole country.\n",
            0.03
        )
        time.sleep(1)

        self.type_text(
            "Now, one person has decided to fight back.\n",
            0.03
        )
        time.sleep(1)

        self.type_text(
            "That person is YOU.\n",
            0.05
        )

        time.sleep(1.5)

        input("\nPress Enter to continue...")

    # =============================
    # START GAME
    # =============================

    def start(self):

        data = load_game()

        if data:

            print("\n💾 SAVE FILE DETECTED")
            print("[1] Continue Previous Game")
            print("[2] New Game")

            choice = input("> ")

            if choice == "1":

                self.player = Player(data["name"])

                self.player.hp = data["hp"]
                self.player.level = data["level"]
                self.player.exp = data["exp"]

                self.player.pesos = data["pesos"]

                self.player.weapon = data["weapon"]

                self.player.inventory = data["inventory"]

                self.player.ammo = data["ammo"]
                self.player.arrows = data["arrows"]

                self.player.skills = data["skills"]

                self.player.revives = data["revives"]

                self.run(data["enemy_index"])

                return

        self.intro()

        name = input("\nEnter Name: ")

        self.player = Player(name)

        print("\nChoose Weapon")
        print("[1] Sword")
        print("[2] Gun")
        print("[3] Archery")

        c = input("> ")

        if c == "2":

            self.player.weapon = "gun"

        elif c == "3":

            self.player.weapon = "archery"

        self.run(0)

    # =============================
    # MAIN GAME LOOP
    # =============================

    def run(self, start_index):

        for i in range(start_index, len(self.enemies)):

            enemy = self.enemies[i]

            # =============================
            # AREA DISPLAY
            # =============================

            if enemy.name in ["Tanod Toni", "SK Member Jose", "Kapitan Mandy"]:

                print('''\n 
                             ____    _    ____      _    _   _  ____    _ __  __
                            | __ )  / \  |  _ \    / \  | \ | |/ ___|  / \\ \ / /
                            |  _ \ / _ \ | |_) |  / _ \ |  \| | |  _  / _ \\ V / 
                            | |_) / ___ \|  _ <  / ___ \| |\  | |_| |/ ___ \| |  
                            |____/_/   \_\_| \_\/_/   \_\_| \_|\____/_/   \_\_|  ''')
                print("\n⚲ AREA: Barangay Hall")

            elif enemy.name in ["Counselor Rico", "Vice Mayor Luna", "Mayor Castillo"]:

                print('''\n 
                     __  __ _   _ _   _ ___ ____ ___ ____   _    _     ___ _______   __
                    |  \/  | | | | \ | |_ _/ ___|_ _|  _ \ / \  | |   |_ _|_   _\ \ / /
                    | |\/| | | | |  \| || | |    | || |_) / _ \ | |    | |  | |  \ V / 
                    | |  | | |_| | |\  || | |___ | ||  __/ ___ \| |___ | |  | |   | |  
                    |_|  |_|\___/|_| \_|___\____|___|_| /_/   \_\_____|___| |_|   |_|  ''')
                print("\n⚲ AREA: Municipal Hall")

            elif enemy.name == "Governor Reyes":

                print("\n================ MUNICIPALITY AREA ================")
                print("\n⚲ AREA: Provincial Office")

            elif enemy.name == "Senator Ezkidero":

                print('''
                     __  __    _    _        _    ____    _     /\/|   _    _   _  ____ 
                    |  \/  |  / \  | |      / \  / ___|  / \   |/\/   / \  | \ | |/ ___|
                    | |\/| | / _ \ | |     / _ \| |     / _ \ | \| | / _ \ |  \| | |  _ 
                    | |  | |/ ___ \| |___ / ___ \ |___ / ___ \| .` |/ ___ \| |\  | |_| |
                    |_|  |_/_/   \_\_____/_/   \_\____/_/   \_\_|\_/_/   \_\_| \_|\____|''')
                print("\n⚲ AREA: Senate Building")

            else:

                print("\n================ MALACAÑANG AREA ================")
                print("\n⚲ AREA: Malacañang Palace")

            print(f"×̷̷͜×̷ Enemy: {enemy.name}")

            # =============================
            # MOCKING WORDS
            # =============================

            if enemy.name == "Tanod Toni":

                print('\n" Yan lang ba ang lakas mo? HA! mahina "')

            elif enemy.name == "SK Member Jose":

                print('\n" Sa baranggay palang, hirap ka na "')

            elif enemy.name == "Kapitan Mandy":

                print('\n" hinding hindi mo ako matatalo "')

            elif enemy.name == "Counselor Rico":

                print('\n" Akala ko ba nag-improve ka? sobrang hina mo parin! "')

            elif enemy.name == "Vice Mayor Luna":

                print('\n" bawat desisyon mo, mali. "')

            elif enemy.name == "Mayor Castillo":

                print('\n" Nakakatawa ka, HAHAHAHAHA! Akala mo ikaw ang may kontrolado. "')

            elif enemy.name == "Senator Ezkidero":

                print('\n" Tignan mo sarili mo.. yan na ang pinakamataas mo? "')

            elif enemy.name == "President VBM":

                print('\n" Hindi ka mahalaga. Isa ka lang sa mga mahihina. "')

            # =============================
            # FIGHT
            # =============================

            result = fight(self.player, enemy)

            if not result:

                print("\n💀 GAME OVER")
                return

            print(f"\nꪜ Defeated {enemy.name}!")

            save_game(self.player, i + 1)

            # =============================
            # STORY UPDATES
            # =============================

            if enemy.name == "Tanod Toni":

                print("\n🕮 STORY UPDATE")
                self.type_text(
                    "After defeating Tanod Toni, people in the barangay slowly started speaking up.",
                    0.03
                )

            elif enemy.name == "Kapitan Mandy":

                print("\n🕮 STORY UPDATE")

                self.type_text(
                    "The corruption in the barangay was finally exposed.",
                    0.03
                )

                self.type_text(
                    "But the real masterminds were hiding in the municipality.",
                    0.03
                )

            elif enemy.name == "Governor Reyes":

                print("\n🕮 STORY UPDATE")

                self.type_text(
                    "The people started realizing how deep corruption really was.",
                    0.03
                )

                self.type_text(
                    "But the biggest leaders were still untouched.",
                    0.03
                )

            elif enemy.name == "Senator Ezkidero":

                print("\n🕮 STORY UPDATE")

                self.type_text(
                    "The final enemy has appeared.",
                    0.03
                )

                self.type_text(
                    "The leader protecting corruption is waiting in Malacañang Palace.",
                    0.03
                )

            # =============================
            # SHOP
            # =============================

            shop(self.player)

            # =============================
            # FINAL ENDING
            # =============================

            if enemy.name == "President VBM":

                print("\n⚡︎ FINAL STORY\n")

                self.type_text(
                    "After corruption ended in the Philippines, everything slowly changed.\n",
                    0.03
                )

                time.sleep(1)

                self.type_text(
                    "Government services became fast and fair, with no need for bribes or connections.\n",
                    0.03
                )

                time.sleep(1)

                self.type_text(
                    "Schools improved, hospitals had enough supplies, and public projects were finally finished properly.\n",
                    0.03
                )

                time.sleep(1)

                self.type_text(
                    "Businesses grew because rules were clear, and more jobs were created.\n",
                    0.03
                )

                time.sleep(1)

                self.type_text(
                    "People began to trust the government again and feel hopeful about the future.\n",
                    0.03
                )

                time.sleep(1)

                self.type_text(
                    "Life was still not perfect, but it became more honest, more equal, and more focused on real progress for everyone.\n",
                    0.03
                )

                time.sleep(2)

                print('''     
                              ____ ___  _   _  ____ ____      _  _____ ____  _ _ _ 
                             / ___/ _ \| \ | |/ ___|  _ \    / \|_   _/ ___|| | | |
                            | |  | | | |  \| | |  _| |_) |  / _ \ | | \___ \| | | |
                            | |__| |_| | |\  | |_| |  _ <  / ___ \| |  ___) |_|_|_|
                             \____\___/|_| \_|\____|_| \_\/_/   \_\_| |____/(_|_|_)''')
                print('''   
                            __   _____  _   _    ____ ___  __  __ ____  _     _____ _____ _____ 
                            \ \ / / _ \| | | |  / ___/ _ \|  \/  |  _ \| |   | ____|_   _| ____|
                             \ V / | | | | | | | |  | | | | |\/| | |_) | |   |  _|   | | |  _|  
                              | || |_| | |_| | | |__| |_| | |  | |  __/| |___| |___  | | | |___ 
                              |_| \___/ \___/   \____\___/|_|  |_|_|   |_____|_____| |_| |_____|''')
                print('''    
                             ____  _   _    _    ____   _____        ______     ___  _____ 
                            / ___|| | | |  / \  |  _ \ / _ \ \      / / ___|   / _ \|  ___|
                            \___ \| |_| | / _ \ | | | | | | \ \ /\ / /\___ \  | | | | |_   
                             ___) |  _  |/ ___ \| |_| | |_| |\ V  V /  ___) | | |_| |  _|  
                            |____/|_|_|_/_/_  \_\____/ \___/__\_/\_/ _|____/  _\___/|_|    
                             / ___/ _ \|  _ \|  _ \| | | |  _ \_   _|_ _/ _ \| \ | | |     
                            | |  | | | | |_) | |_) | | | | |_) || |  | | | | |  \| | |     
                            | |__| |_| |  _ <|  _ <| |_| |  __/ | |  | | |_| | |\  |_|     
                             \____\___/|_| \_\_| \_\\___/|_|    |_| |___\___/|_| \_(_)     ''')