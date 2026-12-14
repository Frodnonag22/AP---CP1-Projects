import time

def clear_terminal():
    """clears the terminal"""
    print("\033[H\033[J", end="")
clear_terminal()

red = "\033[38;5;196m"
green = "\033[38;5;46m"
reset = "\033[0m"

for i in range(1, 201):
    clear_terminal()
    print(f"Loading. . . \n ")
    print(f"{green}{'█' * i}{red}{'█' * (200 - i)}{reset}")
    time.sleep(0.05)
    clear_terminal()