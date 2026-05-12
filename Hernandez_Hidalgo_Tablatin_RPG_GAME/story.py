# =========================
# story.py
# =========================

import time
import random


def type_text(text):

    for char in text:
        print(char, end="", flush=True)
        time.sleep(0.03)

    print()


def intro():

    print('''\n  ____  _   _    _    ____   _____        ______     ___  _____ 
                / ___|| | | |  / \  |  _ \ / _ \ \      / / ___|   / _ \|  ___|
                \___ \| |_| | / _ \ | | | | | | \ \ /\ / /\___ \  | | | | |_   
                ___) |  _  |/ ___ \| |_| | |_| |\ V  V /  ___) | | |_| |  _|  
                |____/|_|_|_/_/_  \_\____/ \___/__\_/\_/ _|____/  _\___/|_|    
                / ___/ _ \|  _ \|  _ \| | | |  _ \_   _|_ _/ _ \| \ | |       
                | |  | | | | |_) | |_) | | | | |_) || |  | | | | |  \| |       
                | |__| |_| |  _ <|  _ <| |_| |  __/ | |  | | |_| | |\  |       
                \____\___/|_| \_\_| \_\\___/|_|    |_| |___\___/|_| \_|        \n''')

    type_text("It started in the barangay hall...")
    type_text("Small favors for friends and family.")
    type_text("Then corruption spread everywhere.")
    type_text("Now the country is suffering.")
    type_text("Fight corruption and save the people!")

    print()


def show_area(area):

    print("\n========================")
    print(f"⚲ AREA: {area}")
    print("========================")


barangay_mock = [
    "Yan lang ba ang lakas mo? HA! mahina",
    "Sa barangay palang, hirap ka na",
    "Hinding hindi mo ako matatalo"
]

municipality_mock = [
    "Akala ko ba nag-improve ka? sobrang hina mo parin!",
    "Bawat desisyon mo, mali.",
    "Nakakatawa ka, HAHAHAHAHA!"
]

malacanang_mock = [
    "Tignan mo sarili mo.. yan na ang pinakamataas mo?",
    "Ginamit mo na lahat, pero wala ka parin kwenta.",
    "Hindi ka mahalaga."
]


def enemy_mock(area):

    print("\n◛ Enemy Says:")

    if area == "Barangay":
        print(random.choice(barangay_mock))

    elif area == "Municipality":
        print(random.choice(municipality_mock))

    elif area == "Malacañang":
        print(random.choice(malacanang_mock))