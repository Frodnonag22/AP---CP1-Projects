# AP Final Project Pseudocode

import random

user_health = 40
jump_distance = 1
strength_modifier = 0
dexterity_modifier = 0
user_defence = 15
wolfos_health = 15
items = ["bottle 1", "fairy"]
notes = ["Wolfos weaknesses: Simple creature, 15 health"]
defeated_ghost = False

def check_notes(notes):
    print()
    print("Notes:")
    for note in notes:
        print(f"    {note}")
    while True:
        new_note = input("What note would you like to add, type 'done' when finished")
        if new_note == "done":
            break
        else:
            print(f"{new_note} added")
            notes.append(new_note)

def wolfos_user_turn(user_health, wolfos_health, strength_modifier):
    """Runs the user's turn against the wolf"""
    print(f"Your current stats are: \nHealth: {user_health} \nArmor Class: 15 \nAttack: D20 + {strength_modifier}")
    type_attack = int(input("What would you like to do? \n1. Normal Attack \n2. Heal \n3. Check Notebook"))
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

def ghost_combat(user_health, items, dexterity_modifier):
    # Runs the fight against the ghost
    ghost_health = 6
    print(f"Health is currently {user_health}")
    print("The ghost split into 6, which one do you hit 1-6: ", end="")
    while ghost_health > 0 and user_health > 0:
        ghost_hit = int(input(""))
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
        dragon_hit = int(input("Would you like to \n1. Shoot the dragon \n2. Hammer it?"))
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
            print(f"Current health is {user_health}")
            user_health -= 8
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
            pass
        else:
            if dragon_location%2 == 0:
                print("The dragon lunges into the air!")
            elif dragon_location%2 == 1:
                print("The dragon lands back down!")
    return defeated_dragon, user_health

"""def run_game():
    """"""Runs the game""""""
    print("You are walking through a thick forest with mist surrounding you. You approach a tunnel that leads to a large underground cave. as you aproach, ", end="")
    wolfos_combat(user_health, wolfos_health, items, strength_modifier)
    main_room()

def main_room():
    """"""Runs the central room of the game""""""

run_game()"""