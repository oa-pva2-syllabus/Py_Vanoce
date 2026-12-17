import os
import random
import time

from colorama import init
from termcolor import colored

# TODO:
#   Rozšiřte seznam barev pro osvětlení lightColors
#   (dostupné barvy: red, green, yellow, blue, magenta, cyan, white)


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


textColors = ['red', 'green', 'yellow', 'blue', 'magenta', 'cyan', 'white']
lightColors = ['yellow', 'cyan', 'magenta']

init()
try:
    while True:
        print('Program ukončíte klávesami Ctrl+C')
        for i in range(1, 30, 2):  # koruna stromu
            crown = ''
            for _ in range(i):  # každý druhý znak v průměru svítí
                if random.random() < 0.5:
                    crown += colored('o', random.choice(lightColors))
                else:
                    crown += colored('*', 'green')
            print('_' * (15 - i // 2) + crown + '_' * (15 - i // 2))
        trunk = colored('mWm', 'yellow')
        for _ in range(3):  # kmen
            print('_' * 14 + trunk + '_' * 14)
        greeting = colored('Merry Christmas', random.choice(textColors))
        print('_' * 8 + greeting + '_' * 8)
        time.sleep(0.4)
        clear()
except KeyboardInterrupt:
    clear()
