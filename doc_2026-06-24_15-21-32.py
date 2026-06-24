from colorama import Fore,init
init(autoreset = True)

RED = Fore.RED
GREEN = Fore.GREEN
YELLOW = Fore.YELLOW
BLUE = Fore.BLUE

inventory = []

print(f"{BLUE} ГРА: ВТЕЧА З ЛАБОРАТОРІЇ")
print(f"\n{YELLOW} Ти прокидаєшся у темному приміщенні")
print(f"{YELLOW} Голова болить та мерехтить світло")
print(f"{YELLOW} Ти не пам ятаєш як сюди попав")

while True:
     text = input("\nВведіть (Почали) щоб запустити гру: ").lower()
     if text == "почали":
         print(f"\n{GREEN} Гра починається")
         break
     else:
         print(f"{RED} Спробуй ще раз")
while True:
    print(f"\n{BLUE} Кімната 1")
    print("1. Оглянути стіл")
    print("2. Відкрити шафу")
    print("3. Підійти до дверей")
    while True:
        choise = input("Зроби вибір: ")
        if choise == "1" or choise == "2" or choise == "3":
            break
        print(f"{RED} Повторіть спробу")
    if choise == "1":
        print(f"{GREEN} Ти знайшов на столі ключ")
        if "Ключ" not in inventory:
            inventory.append("Ключ")
        else:
            print(f"{YELLOW} Тут більше нічого немає")
    elif choise == "2":
        print(f"{YELLOW} Шафа порожня")
    elif choise == "3":
        if "Ключ" in inventory:
            print(f"{GREEN} Ти відкрив двері та вийшов у коридор")
            break
        else:
            print(f"{RED} Двері зачиненні,потрібен ключ")
while True:
    print(f"\n{BLUE} Коридор")
    print("1. Піти ліворуч")
    print("2. Піти праворуч")
    while True:
        way = input("Зроби вибір: ")
        if way == "1" or way == "2":
            break
        else:
            print(f"{RED} Повторіть попитку")
    if way == "1":
        print(f"{YELLOW} Тупик,але ти помітив вентиляцію")
        while True:
            print("1. Пролізти по вентиляції")
            print("2. Повернутися назад")
            choise1 = input("Зроби свій вибір: ")
            if choise1 == "1" or choise == "2":
                break
            else:
                print(f"{RED} Спробуй ще раз")
        if choise1 == "1":
            print(f"{GREEN} Ти проліз у вентиляцію і опинився в технічній кімнаті")
            print(f"{GREEN} Ти знайшов карту доступу")
            inventory.append("Карта доступу")
            break
        elif choise1 == "2":
            print(f"{YELLOW} Ти повернувся до коридору")
    elif way == "2":
        print(f"{GREEN} Ти йдеш освітленим коридором і чуєш шум вентиляції позаду")
        break
while True:
    print(f"\n{BLUE} Кімната 2")
    print("1. Натиснути червону кнопку")
    print("2. Оглянути панель керування")
    print("3. Пройти далі")
    while True:
        choise2 = input("Зроби свій вибір: ")
        if choise2 == "1" or choise2 == "2" or choise2 == "3":
            break
        else:
            print(f"{RED} Спробуй ще раз")
    if choise2 == "1":
        print(f"{RED} Спрацювала сигналізація")
    elif choise2 == "2":
        print(f"{YELLOW} Ти вимкнув сигналізацію")
    elif choise2 == "3":
        print(f"{GREEN} Ти переходиш у наступну кімнату")
        break
while True:
    print(f"\n{BLUE} Двері зі сканером")
    if "Карта доступу" in inventory:
        print(f"{GREEN} У тебе є карта доступу")
        while True:
            print("1. Прикласти карту")
            print("2. Відійти")
            choise3 = input("Зроби свій вибір: ")
            if choise3 == "1" or choise3 == "2" or choise3 == "3":
                break
            else:
                print(f"{RED} Спробуй ще раз")
        if choise3 == "1":
            print(f"{GREEN} Двері відкрилися")
            break
        elif choise3 == "2":
            print(f"{YELLOW} Ти оглядаєш кімнату ще раз")
    else:
        print(f"{RED} У тебе немає карти доступу")
        while True:
            print("1. Повернутися назад")
            choise4 = input("Введіть 1:")
            if choise4 == "1":
                print(f"{YELLOW} Ти повернувся")
                break
        break
while True:
    print(f"\n{BLUE} Останній коридор")
    print("1. Бігти сходами")
    print("2. Зайти в ліфт")
    print("3. Спробувати запасний вихід")
    while True:
        choise5 = input("Зроби вибір: ")
        if choise5 == "1" or choise5 == "2" or choise5 == "3":
            break
        else:
            print(f"{RED} Спробуй ще раз")
    if choise5 == "1":
        print(f"{GREEN} Ти біжиш сходами і вибігаєш на вулицю")
        print(f"{GREEN} Ти врятувався")
        break
    elif choise5 == "2":
        print(f"{RED} Ліфт застряг,охорона знайшла тебе")
        print(f"{RED} Кінець гри")
        break
    elif choise5 == "3":
        print(f"{YELLOW} Запасні двері ведеть у двір.")
        print(f"{GREEN} Ти тихо втік")
        break
print(f"\n{BLUE} Кінець гри")
