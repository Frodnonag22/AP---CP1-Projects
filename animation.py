import time
import random

def clear_terminal():
    """clears the terminal"""
    print("\033[H\033[J", end="")
clear_terminal()

red = "\033[38;5;196m"
green = "\033[38;5;46m"
reset = "\033[0m"

for j in range(100):
    percentage = 0
    for i in range(1, 201):
        clear_terminal()
        print(f"Loading. . . \n ")
        print(f"{green}{'█' * i}{red}{'█' * (200 - i)}{reset}\n")
        percentage += 0.5
        print(f"{percentage}% done")
        time.sleep(random.uniform(0.01, 1))
        if i > 197:
            time.sleep(5)
        elif 1 > 195:
            time.sleep(3)
        elif i > 190:
            time.sleep(2)
        elif i > 180:
            time.sleep(1.5)
        clear_terminal()