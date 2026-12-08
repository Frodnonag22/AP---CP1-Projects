# AP Final Project Pseudocode

import random
import sys as s
import time as t

user_health = 40
jump_distance = 1
strength_modifier = 0
dexterity_modifier = 0
user_defence = 15
wolfos_health = 16
items = ["bottle", "fairy"]
notes = ["Wolfos weaknesses: Simple creature, 15 health"]
ice_trap = True
defeated_ghost = False
defeated_dragon = False

def print(text: any = "", delay: float = 0.005, end = "\n"):
    """Types out text slowly"""
    for char in str(text):
        s.stdout.write(f"{char}")
        s.stdout.flush()
        if char == "." or char == "?" or char == "!":
            t.sleep(delay*4)
        t.sleep(delay)
    s.stdout.write(end)
    s.stdout.flush()

def cool_input(prompt: str, delay: float = 0.005):
  """Types out inputs slowly"""
  for char in prompt:
    s.stdout.write(f"{char}")
    s.stdout.flush()
    if char == "." or char == "?" or char == "!":
        t.sleep(delay*4)
    t.sleep(delay)
  return input()

def idiot_proof(message, low_range: int, high_range : int):
    while True:
        true = True
        while true:
            try:
                action = int(cool_input(message))
            except:
                print("Invalid input")
            else: 
                true = False
        if action >= low_range and action <= high_range:
            break
        else:
            print("Input out of range")
    return action

def check_notes(notes):
    print()
    print("Notes:")
    for note in notes:
        print(f"    {note}")
    while True:
        new_note = cool_input("What note would you like to add, type 'done' when finished")
        if new_note == "done":
            break
        else:
            print(f"{new_note} added")
            notes.append(new_note)

def wolfos_user_turn(user_health, wolfos_health, strength_modifier):
    """Runs the user's turn against the wolf"""
    print(f"Your current stats are: \nHealth: {user_health} \nArmor Class: 15 \nAttack: D20 + {strength_modifier}")
    type_attack = idiot_proof("What would you like to do? \n1. Normal Attack \n2. Heal \n3. Check Notebook ", 1, 3)
    if type_attack == 1:
        if 8 <= random.randint(1, 20) + strength_modifier:
            damage = random.randint(1, 8) + strength_modifier
            wolfos_health -= damage
            print(f"You dealt {damage} damage to the Wolfos")
        else:
            print("You missed")
    elif type_attack == 2:
        if "fairy" in items:
            user_health = 40
            items.remove("fairy")
            items.append("bottle")
        else:
            print("You don't have any healing items")
    else:
        check_notes(notes)
    return wolfos_health, user_health

def wolfos_turn(user_health, wolfos_health):
    """Runs the wolf's turn"""
    wolfos_roll = random.randint(1, 20)
    wolfos_attack = random.randint(1, 3)
    if wolfos_attack == 1:
        if wolfos_roll <= user_defence:
            damage = random.randint(1, 8)
            user_health -= damage
            print(f"Wolfos dealt {damage} damage")
        else: 
            print("Wolfos missed")
    else:
        if wolfos_roll <= user_defence:
            user_health -= 4
            print("Wolfos dealt 4 damage")
        else: 
            print("Wolfos missed")
    return wolfos_health, user_health

def wolfos_combat(user_health, wolfos_health, items, strength_modifier):
    """Runs the fight against the wolfos"""
    print("you encounter a wolfos")
    starter = 1
    while wolfos_health > 0 and user_health > 0:
        if starter%2 == 1:
                wolfos_health, user_health = wolfos_user_turn(user_health, wolfos_health, strength_modifier)
                print()
        else:
            wolfos_health, user_health = wolfos_turn(user_health, wolfos_health)
            print()
        starter += 1
        if user_health <= 0 and "fairy" in items:
            print("Your fairy has saved you, you are back at full health")
            print()
            items.remove("fairy")
            items.append("bottle")
            user_health = 40
        elif wolfos_health <= 0:
            print("You have defeated the wolfos")
            print()
            strength_modifier += 3
        elif user_health <= 0:
            print("You died")
            print()
        else:
            pass
    return user_health, strength_modifier, items

def ghost_combat(user_health, items, dexterity_modifier):
    # Runs the fight against the ghost
    ghost_health = 6
    print(f"Health is currently {user_health}")
    print("The ghost split into 6, which one do you hit 1-6: ", end="")
    while ghost_health > 0 and user_health > 0:
        ghost_hit = idiot_proof("", 1, 6)
        if ghost_hit == 3 and random.randint(1, 20) + dexterity_modifier > 10:
            print("You hit the ghost!")
            ghost_health -= 1
        elif ghost_hit != 3: 
            print("You hit the false ghost.")
            print("The ghost attacks")
            print("The ghost dealt 8 damage")
            user_health -= 8
        else:
            print("You missed")
            print("The ghost attacks")
            print("The ghost dealt 4 damage")
            user_health -= 4
        if ghost_health > 0 and user_health > 0:
            print(f"Health is currently {user_health}")
            print("The ghost split into 6 again, which one do you hit 1-6: ", end="")
        if ghost_health <= 0:
            defeated_ghost = True
            dexterity_modifier += 3
            items.append("hammer")
        elif user_health <= 0 and "fairy" in items:
            print("Your fairy has saved you, you are back at full health")
            items.remove("fairy")
            items.append("bottle")
            user_health = 40
        elif user_health <= 0:
            print("You died")
    return defeated_ghost, user_health, items, dexterity_modifier

def dragon_combat(user_health, dexterity_modifier, strength_modifier):
    """Runs the fight against the final boss"""
    dragon_health = 40
    dragon_location = 1
    while dragon_health > 0 and user_health > 0:
        dragon_hit = int(cool_input("Would you like to \n1. Shoot the dragon \n2. Hammer it?"))
        if (dragon_location % 2)+1 == dragon_hit and random.randint(1, 20) + dexterity_modifier + strength_modifier > 12:
            print("You hit the dragon!")
            dragon_health -= random.randint(1, 10) + dexterity_modifier + strength_modifier
            print()
        elif (dragon_location % 2)+1 == dragon_hit:
            print("You missed")
            print("The dragon attacks")
            damage = random.randint(1, 8)
            print(f"It dealt {damage} damage")
            user_health -= damage
            print(f"Current health is {user_health}")
            print()
        elif dragon_hit != dragon_location: 
            print("You used the wrong item.")
            print("The dragon attacks")
            print("The dragon dealt 8 damage")
            user_health -= 8
            print(f"Current health is {user_health}")
            print()
        if dragon_health <= 0:
            print("You killed the dragon!!")
            defeated_dragon = True
        else:
            defeated_dragon = False
        if user_health <= 0 and "fairy" in items:
            print("Your fairy has saved you, you are back at full health")
            print()
            items.remove("fairy")
            items.append("bottle")
            user_health = 40
        elif user_health <= 0:
            print("You died")
        dragon_location += 1
        if defeated_dragon:
            print("The dragon's head falls from the sky, shattering on impact. The dust gathers to form a large key. you pick it up.")
            items.append("Large key")
        else:
            if dragon_location%2 == 0:
                print("The dragon launches into the air!")
            elif dragon_location%2 == 1:
                print("The dragon lunges to the floor")
    return defeated_dragon, user_health

def forest_room():
    while True:
        if defeated_dragon:
            break
        elif user_health < 1:
            break
        

def cave_room():
    while True:
        if defeated_dragon:
            break
        elif user_health < 1:
            break

def electricity_room():
    while True:
        if defeated_dragon:
            break
        elif user_health < 1:
            break

def castle_room():
    while True:
        if defeated_dragon:
            break
        elif user_health < 1:
            break

def fire_room():
    while True:
        if defeated_dragon:
            break
        elif user_health < 1:
            break

def water_room():
    while True:
        if defeated_dragon:
            break
        elif user_health < 1:
            break

def shadow_room():
    while True:
        if defeated_dragon:
            break
        elif user_health < 1:
            break

def spirit_room():
    while True:
        if defeated_dragon:
            break
        elif user_health < 1:
            break

def main_room():
    """Runs the central room of the game"""
    while True:
        if defeated_dragon:
            break
        elif user_health < 1:
            break
        print("")
        action = int(idiot_proof("What would you like to do: ", 1, 10))
        if action == 1:
            forest_room()

def run_game(user_health, items, strength_modifier):
    """Runs the game"""
    while user_health > 0 and not defeated_dragon:
        print("You are walking through a thick forest with mist surrounding you. You approach a tunnel that leads to a large underground room. As you aproach, ", end="")
        user_health, strength_modifier, items = wolfos_combat(user_health, wolfos_health, items, strength_modifier)
        if user_health <= 0:
            continue
        else:
            print("Now, with the wolfos dead, you enter the tunnel.")
            print("You enter the room and see a table in the middle, a strange blue fireplace on the wall and 8 diferent doors.")
            print("The entrance slams shut behind you. You turn around to see chains coming from each corner towards the center of the large door.")
            print("The chains conects and melt into a large padlock that can only be unlcoked with a specific key.")
            print("You take a second look around the room. You see that the 8 different doors each have an emblem above them.")
            print("The first with a tree \nThe second with a cave \nThe third with a lightning bolt \nThe fourth with a castle \nThe fifth with a fire \nThe sixth with a water droplet \nThe seventh with a dark orb \nThe eighth with a dark purple ghost")
            main_room()

run_game(user_health, items, strength_modifier)