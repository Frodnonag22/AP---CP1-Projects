# AP Final Project Pseudocode

import random
import sys as s
import time as t

bomb_count = 0
died = False
user_health = 40
jump_distance = 1
strength_modifier = 0
dexterity_modifier = 0
user_defence = 15
wolf_health = 16
items = ["bottle", "fairy"]
notes = ["wolf weaknesses: Simple creature, 15 health"]
ice_trap = True
defeated_ghost = False
defeated_dragon = False

def clear_terminal():
    """clears the terminal"""
    print("\033[H\033[J", end="")

clear_terminal()

red = "\033[38;5;196m"
green = "\033[38;5;46m"
reset = "\033[0m"

for i in range(1, 201):
    clear_terminal()
    if i < 51:
        print(f"Loading assets. . . \n ")
    elif i < 101:
        print(f"Rendering 8K ultra-HD text. . . \n ")
    elif i < 151:
        print(f"Downloading more RAM for the dictionary. . .\n ")
    else:
        print(f"Compiling imaginary graphics. . .\n ")
    print(f"{green}{'█' * i}{red}{'█' * (200 - i)}{reset}")
    t.sleep(0.05)
    clear_terminal()

print("Done!\n")
print(f"{green}{'█' * 200}{red}{'█' * (200 - 200)}{reset}")
t.sleep(5)
clear_terminal()

def cool_print(text: any = "", delay: float = 0.05, end = "\n"):
    """Types out text slowly"""
    for char in str(text):
        s.stdout.write(f"{char}")
        s.stdout.flush()
        if char == "." or char == "?" or char == "!":
            t.sleep(0.25)
        t.sleep(delay)
    s.stdout.write(end)
    s.stdout.flush()

cool_print("This is the default typing speed")
cool_print("WARNING: THIS CANNOT BE CHANGED!")

while True:
    while True:
        try:
            type_speed = float(input("What typing speed would you like, 0.05 is the default, slowest speed possible is 0.5, fastest is 0.0025: "))
        except:
            cool_print("Invalid input")
        else:
            break
    if type_speed < 0.0025 or type_speed > 0.5:
        cool_print("Input out of range")
    else:
        break

def clear_terminal():
    """clears the terminal"""
    print("\033[H\033[J", end="")

for i in range(1, 201):
    clear_terminal()
    print(f"Applying text speed. . . \n ")
    print(f"{green}{'█' * i}{red}{'█' * (200 - i)}{reset}")
    t.sleep(0.05)
    clear_terminal()

print("Done!\n")
print(f"{green}{'█' * 200}{red}{'█' * (200 - 200)}{reset}")
t.sleep(5)
clear_terminal()

def print(text: any = "", delay: float = type_speed, end = "\n"):
    """Types out text slowly"""
    for char in str(text):
        s.stdout.write(f"{char}")
        s.stdout.flush()
        if char == "." or char == "?" or char == "!":
            t.sleep(0.25)
        t.sleep(delay)
    s.stdout.write(end)
    s.stdout.flush()

print("This is how fast all text will be typed for the game", type_speed)
clear_terminal()

def cool_input(prompt: str, delay: float = type_speed):
    """Types out inputs slowly"""
    for char in prompt:
        s.stdout.write(f"{char}")
        s.stdout.flush()
        if char == "." or char == "?" or char == "!":
            t.sleep(delay*4)
        t.sleep(delay)
    user_input = input()
    print()
    return user_input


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

def wolf_user_turn(user_health, wolf_health, strength_modifier):
    """Runs the user's turn against the wolf"""
    print(f"Your current stats are: \nHealth: {user_health} \nArmor Class: 15 \nAttack: D20 + {strength_modifier}")
    type_attack = idiot_proof("What would you like to do? \n1. Normal Attack \n2. Heal \n3. Check Notebook \n", 1, 3)
    if type_attack == 1:
        if 6 <= random.randint(1, 20) + strength_modifier:
            damage = random.randint(1, 8) + strength_modifier
            wolf_health -= damage
            print(f"You dealt {damage} damage to the wolf")
        else:
            print("You missed")
    elif type_attack == 2:
        if "fairy" in items:
            print("You take out your fairy, and it heals you completely.")
            user_health = 40
            items.remove("fairy")
            items.append("bottle")
        else:
            print("You don't have any healing items")
    else:
        check_notes(notes)
    return wolf_health, user_health

def wolf_turn(user_health, wolf_health):
    """Runs the wolf's turn"""
    wolf_roll = random.randint(1, 20)
    wolf_attack = random.randint(1, 3)
    if wolf_attack == 1:
        if wolf_roll <= user_defence:
            damage = random.randint(1, 8)
            user_health -= damage
            print(f"The wolf dealt {damage} damage")
        else: 
            print("The wolf missed")
    else:
        if wolf_roll <= user_defence:
            user_health -= 4
            print("The wolf dealt 4 damage")
        else: 
            print("The wolf missed")
    return wolf_health, user_health

def wolf_combat(user_health, wolf_health, items, strength_modifier):
    """Runs the fight against the wolf"""
    print(" a wolf! \nIt lowers its head and bares its teeth. Before you can react, it lunges toward you.\nYou have no choice but to fight.")
    starter = 1
    while wolf_health > 0 and user_health > 0:
        if starter%2 == 1:
                wolf_health, user_health = wolf_user_turn(user_health, wolf_health, strength_modifier)
                print()
        else:
            wolf_health, user_health = wolf_turn(user_health, wolf_health)
            print()
        starter += 1
        if user_health <= 0 and "fairy" in items:
            print("Your fairy has saved you, you are back at full health")
            print()
            items.remove("fairy")
            items.append("bottle")
            user_health = 40
        elif wolf_health <= 0:
            print("You have defeated the wolf")
            print()
            strength_modifier += 3
        elif user_health <= 0:
            print("You died")
            print()
        else:
            pass
    return user_health, strength_modifier, items

def ghost_combat(user_health, items, dexterity_modifier):
    """Runs the fight against the ghost"""
    ghost_health = 6
    print(f"Health is currently {user_health}")
    print("The ghost split into 6, which one do you hit 1-6: ", end="")
    while ghost_health > 0 and user_health > 0:
        ghost_hit = idiot_proof("\n", 1, 6)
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
            print("The ghost splits into six again, which one do you hit 1-6: ", end="")
        if ghost_health <= 0:
            print("You killed the ghost! The ghost lets out an ear-piercing shriek. Its body begins to crack and crumble, slowly dissolving into thousands of tiny purple particles.\nThe chamber falls silent.\nWhere the ghost once stood, a brilliant purple fragment floats above the ground.\nUnlike the other shards, this one seems almost alive. Its surface pulses with a strange rhythm, and faint whispers echo from within it.\nAs you reach out, the fragment suddenly flashes.\nFor an instant, you see an enormous pair of glowing red eyes staring back at you.\nThen the vision disappears.\nYou take the final shard.\nSuddenly, the entire dungeon begins to tremble.\nSomewhere deep below, something has awakened.\nYou have collected all eight shards. Whatever happens next, there is no turning back.")
            defeated_ghost = True
            dexterity_modifier += 3
            items.append("hammer")
        elif user_health <= 0 and "fairy" in items:
            print("Your fairy has saved you, you are back at full health")
            print("The ghost splits into six again, which one do you hit 1-6: ", end="")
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
    print("You place the gems into their spots, hands shaking. They glow and the enormous door slowly creaks open.\nBeyond it lies a cavern so large that its ceiling disappears into darkness. In the center, a lake of molten lava illuminates the walls with an eerie orange glow.\nYou take a few cautious steps forward.\nSuddenly, the lava begins to bubble.\nA massive shape rises from beneath the surface. Two enormous wings unfold, scattering molten rock across the cavern floor.\nThe dragon lets out a deafening roar.\nTwo enormous red eyes lock onto yours.\nThe eight shards in your possession begin to pulse with light.\nThe dragon lets out a deafening roar.\nYou finally understand.\nThe shards were never meant to help you escape.\nThey were the key to releasing the creature imprisoned beneath the dungeon.\nThere is no turning back now.")
    while dragon_health > 0 and user_health > 0:
        dragon_hit = int(cool_input("Would you like to \n1. Shoot the dragon \n2. Hammer it "))
        if (dragon_location % 2)+1 == dragon_hit and random.randint(1, 20) + dexterity_modifier + strength_modifier > 16:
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
            break
        dragon_location += 1
        if defeated_dragon == True:
            print("The dragon's head falls from the sky, shattering on impact. The dust gathers to form a large key. You pick it up.")
            items.append("Large key")
        else:
            if dragon_location%2 == 0:
                print("The dragon launches into the air!")
            elif dragon_location%2 == 1:
                print("The dragon lunges to the floor")
    return defeated_dragon, user_health

def forest_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed):
    while True:
        if defeated_dragon == True:
            break
        elif user_health < 1:
            break
        action = idiot_proof("Do you \n1. Climb the first tree \n2. Climb the second tree, \n3. Climb the third tree \n4. Return to the main room \n", 1, 4)
        if action == 1:
            if "gem 1" not in items:
                print("You climb the tree. There's something in the branches. \nYou reach between the branches and carefully pull the strange fragment from its hiding place.\nThe moment your fingers touch it, a soft green light spreads across the surrounding leaves. The branches begin to sway, despite the absence of wind.\nA faint humming fills the air before slowly fading away.\nYou examine the fragment. Its surface resembles polished emerald, with tiny veins of light running through its center.\nYou place it safely in your inventory.\nWhatever this thing is, you have a feeling it belongs somewhere important.")
                items.append("gem 1")
            else: 
                print("You climb the tree and find nothing")
        elif action == 2:
            if ice_trap:
                print("You found what looks like one of the gems.")
                action = idiot_proof("Do you pick it up \n1. Yes \n2. No\n", 1, 2)
                if action == 1:
                    user_health -= 4
                    print("It was an ice trap. You take 4 damage")
                    ice_trap = False
                else: 
                    print("You didn't pick it up")
            else:
                print("You climb the tree and find nothing but a black spot where the false key had been")
        elif action == 3:
            print("There is a carving at the top of the tree.. It says 2-3-1. . . You wonder what it means.")
        else:
            user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed)
    return user_health, defeated_dragon

def cave_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed):
    while True:
        if defeated_dragon == True:
            break
        elif user_health < 1:
            break
        action = idiot_proof("Do you \n1. Grab the strange bulb \n2. Inspect the collapsed wall \n3. Return to the main room \n", 1, 3)
        if action == 1:
            print("Bomb has been added to your gear")
            print("The bomb flower regrows a new bomb.")
            items.append("bomb")
            bomb_count += 1
            if bomb_count == 11:
                print("You pick up the bomb, put it in your inventory, and the others begin to react. Explosion after explosion the bombs blow up. The explosions destroy everything in the area. You, your fairies and even the room itself. \n200 years in the future, someone stumbles upon this dungeon. They go to enter this room, but all there is is a massive hole in the wall and nothing left. The bomb flower, the rubble, everything is gone.")
                user_health = 0
        elif action == 2:
            if "bomb" in items:
                if "gem 2" not in items:
                    items.remove("bomb")
                    print("The wall explodes, and you can see a box and a hole in the ground. You push the box into the hole. The rubble settles as you reach down and retrieve the strange fragment.\nIt feels surprisingly warm against your palm. A faint orange glow pulses from within, illuminating the surrounding stones.\nFor a brief moment, you hear what sounds like a deep rumble beneath the floor.\nThen, just as suddenly, everything goes quiet.\nYou turn the fragment over in your hand. Its rough exterior hides a beautifully smooth crystal beneath.\nYou add it to your inventory. You begin to walk away, when the ceiling collapses again, creating more rubble")
                    items.append("gem 2")
                    bomb_count -= 1
                else:
                    items.remove("bomb")
                    print("The wall explodes, and everything is exactly how you left it. You turn around to leave, and the walls shake causing the ceiling to collapse again.")
                    bomb_count -= 1
            else:
                print("Maybe if you had a bomb, you could blow this up.")
        else:
            user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed)
    return user_health, defeated_dragon

def electricity_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed):
    while True:
        if defeated_dragon == True:
            break
        elif user_health < 1:
            break
        action = idiot_proof("What do you do \n1. Check the swiches \n2. Return to the main room \n", 1, 2)
        if "gem 3" not in items and action == 1:
            switch_order = idiot_proof("What order do you want to hit the switches (ex: 123)\n", 123, 321)
            if switch_order == 231:
                print("As the electrical barrier disappears, the two strange tendrils shrivel and fall to the ground.\nAmong the objects they leave behind, you notice a brilliant blue fragment.\nYou reach down and pick it up. A sudden jolt of electricity travels through your hand, but instead of hurting you, the energy seems to flow into the crystal.\nThe fragment begins to crackle with tiny sparks.\nYou also notice a strange pair of boots lying nearby. They seem to have been infused with some kind of magic.\nYou collect both objects and place them in your inventory.")
                jump_distance = 2
                items.append("gem 3")
                items.append("boots")
                print("Returning to the main room. . .")
                user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed)
            else:
                print("That was not the correct switch order")
        else:
            print("Returning to main room")
            user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed)
    return user_health, defeated_dragon

def castle_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed):
    while True:
        if defeated_dragon == True:
            break
        elif user_health < 1:
            break
        if "gem 4" not in items:
            ghost_action = idiot_proof("Which painting do you want to hit? 1, 2, or 3: \n", 1, 3)
            if ghost_action == 1:
                print("You nail the ghost in the center of its face. It vanishes instantly. The ghost runs to the empty landscape searching for somewhere to run")
                ghost_action = idiot_proof("Which paining do you hit? 1, 2, or 3: \n", 1, 3)
                if ghost_action == 3:
                    print("You hit the ghost in the middle of it's chest. It panics and runs to the only painting left on the wall")
                    ghost_action = idiot_proof("Which paining do you hit? 1, 2, or 3: \n", 1, 3)
                    if ghost_action == 2: 
                        print("You hit the ghost one more time. The final painting crashes to the floor. Its wooden frame splinters, and an eerie purple flame spreads across the canvas.\nThe ghost lets out one final, piercing scream before disappearing into a cloud of dark smoke.\nAs the flames begin to fade, something glimmers beneath the remains of the painting.\nYou kneel down and retrieve a beautiful violet fragment.\nFor a moment, your reflection appears to move independently of you.\nYou blink, and it returns to normal.\nUneasily, you place the shard in your inventory.")
                        items.append("gem 4")
                        user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed)
                    else:
                        print("You fired towards the wrong painting. Something suddenly flashes white, blinding you. Once you awaken, you realize the room has reset.")
                else:
                    print("You fired towards the wrong painting. Something suddenly flashes white, blinding you. Once you awaken, you realize the room has reset.")
            else:
                print("You fired towards the wrong painting. Something suddenly flashes white, blinding you. Once you awaken, you realize the room has reset.")

        else:
            print("This room is completely empty now")
            user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed)
    return user_health, defeated_dragon

def fire_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed):
    while True:
        if defeated_dragon == True:
            break
        elif user_health < 1:
            break
        if "gem 5" not in items:
            while True:
                if defeated_dragon == True:
                    break
                if user_health <= 0:
                    break
                action = idiot_proof("Do you \n1. Return to the main room \n2. Go through the maze of fire \n", 1, 2)
                if action == 2:
                    print("There are numbers on the floor, if the letter aligns with the code, choose it.")
                    print("If you hit the wrong one, you will be lifted by the Hand of Suffering back to the start of the mini-maze")
                    direction = idiot_proof("You walk up to the first path. There are 3 letters, choose one: \n1. F \n2. H \n3. I \n", 1, 3)
                    if direction == 3:
                        direction = idiot_proof("You walk up to the second path. There are 3 letters, choose one: \n1. W \n2. G \n3. P \n", 1, 3)
                        if direction == 2:
                            direction = idiot_proof("You walk up to the third path. There are 3 letters, choose one: \n1. N \n2. F \n3. E \n", 1, 3)
                            if direction == 1:
                                direction = idiot_proof("You walk up to the fourth path. There are 3 letters, choose one: \n1. N \n2. V \n3. I \n", 1, 3)
                                if direction == 3:
                                    direction = idiot_proof("You walk up to the fifth path. There are 3 letters, choose one: \n1. V \n2. S \n3. P \n", 1, 3)
                                    if direction == 1:
                                        direction = idiot_proof("You walk up to the sixth path. There are 3 letters, choose one: \n1. W \n2. O \n3. Q \n", 1, 3)
                                        if direction == 2:
                                            direction = idiot_proof("You walk up to the seventh path. There are 3 letters, choose one: \n1. R \n2. J \n3. P \n", 1, 3)
                                            if direction == 1:
                                                direction = idiot_proof("You walk up to the eighth path. There are 3 letters, choose one: \n1. R \n2. F \n3. N \n", 1, 3)
                                                if direction == 3 and "gem 5" not in items:
                                                    print("You finally make your way through the labyrinth and reach the small pedestal at its center.\nResting upon it is a brilliant red fragment.\nAs you approach, the surrounding flames suddenly grow taller, dancing wildly around the chamber.\nYou carefully pick up the shard. Its surface glows like molten lava, yet it feels perfectly cool to the touch.\nThe flames slowly settle as you place it in your inventory.\nAnother piece of the mysterious puzzle has been recovered.")
                                                    items.append("gem 5")
                                                elif direction == 3:
                                                    print("There is nothing here anymore.")
                                                else:
                                                    print("You walk into a wall of flames, and you burn. \nYou take 6 damage \nThe Hand of Suffering picks you back up and places you in front of the mini-maze.")
                                                    user_health -= 6
                                                    if user_health <= 0 and "fairy" in items:
                                                        print("Your fairy revived you")
                                                        user_health = 40
                                                        items.append("bottle")
                                                        items.remove("fairy") 
                                                        break
                                                    elif user_health <= 0:
                                                        break
                                            else:
                                                print("You walk into a wall of flames, and you burn. \nYou take 6 damage \nThe Hand of Suffering picks you back up and places you in front of the mini-maze")
                                                user_health -= 6
                                                if user_health <= 0 and "fairy" in items:
                                                    print("Your fairy revived you")
                                                    user_health = 40
                                                    items.append("bottle")
                                                    items.remove("fairy") 
                                                    break
                                                elif user_health <= 0:
                                                    break
                                        else:
                                            print("You walk into a wall of flames, and you burn. \nYou take 6 damage \nThe Hand of Suffering picks you back up and places you in front of the mini-maze")
                                            user_health -= 6
                                            if user_health <= 0 and "fairy" in items:
                                                print("Your fairy revived you")
                                                user_health = 40
                                                items.append("bottle")
                                                items.remove("fairy") 
                                                break
                                            elif user_health <= 0:
                                                break
                                    else:
                                        print("You walk into a wall of flames, and you burn. \nYou take 6 damage \nThe Hand of Suffering picks you back up and places you in front of the mini-maze")
                                        user_health -= 6
                                        if user_health <= 0 and "fairy" in items:
                                            print("Your fairy revived you")
                                            user_health = 40
                                            items.append("bottle")
                                            items.remove("fairy") 
                                            break
                                        elif user_health <= 0:
                                            break
                                else:
                                    print("You walk into a wall of flames, and you burn. \nYou take 6 damage \nThe Hand of Suffering picks you back up and places you in front of the mini-maze")
                                    user_health -= 6
                                    if user_health <= 0 and "fairy" in items:
                                        print("Your fairy revived you")
                                        user_health = 40
                                        items.append("bottle")
                                        items.remove("fairy") 
                                        break
                                    elif user_health <= 0:
                                        break
                            else:
                                print("You walk into a wall of flames, and you burn. \nYou take 6 damage \nThe Hand of Suffering picks you back up and places you in front of the mini-maze")
                                user_health -= 6
                                if user_health <= 0 and "fairy" in items:
                                    print("Your fairy revived you")
                                    user_health = 40
                                    items.append("bottle")
                                    items.remove("fairy") 
                                    break
                                elif user_health <= 0:
                                    break
                        else:
                            print("You walk into a wall of flames, and you burn. \nYou take 6 damage \nThe Hand of Suffering picks you back up and places you in front of the mini-maze")
                            user_health -= 6
                            if user_health <= 0 and "fairy" in items:
                                print("Your fairy revived you")
                                user_health = 40
                                items.append("bottle")
                                items.remove("fairy") 
                                break
                            elif user_health <= 0:
                                break
                    else:
                        print("You walk into a wall of flames, and you burn. \nYou take 6 damage \nThe Hand of Suffering picks you back up and places you in front of the mini-maze")
                        user_health -= 6
                        if user_health <= 0 and "fairy" in items:
                            print("Your fairy revived you")
                            user_health = 40
                            items.append("bottle")
                            items.remove("fairy") 
                            break
                        elif user_health <= 0:
                            break
                elif action == 1:
                    print("Returning to the main room. . .")
                    user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed)
        else:
            print("There's nothing left to do here. \nReturning to main room")
            user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed)
    return user_health, defeated_dragon

def water_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed):
    while True:
        if defeated_dragon == True:
            break
        elif user_health < 1:
            break
        if "gem 6" in items:
            print("There is nothing left to do in here. Returning to the main room. . .")
            user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed)
        elif "gem 1" and "gem 2" and "gem 4" and "gem 7" in items:
            print("The water level begins to rise. It fills the area enough to get the gem in here. \nYou carefully swim across the flooded chamber and reach the small stone altar.\nResting upon it is a brilliant blue fragment.\nAs you reach for it, the water around you begins to shimmer. Tiny bubbles rise from the depths, and a faint current swirls around your hand.\nYou retrieve the shard and hold it above the water.\nFor a moment, the entire chamber seems to glow with a deep blue light. Then the water begins to recede.\nYou quickly make your way back to solid ground, keeping the precious fragment safely in your possession.")
            items.append("gem 6")
        else:
            print("The water level is not high enough for you to get across. Do you want to try to jump the gap though")
            action = idiot_proof("1. Yes \n2. No \n", 1, 2)
            if action == 1:
                print("You attempt to jump across the entire gap. You touch the very edge, but don't hit.")
                print("You fall, and fall much too far. You take 4 damage")
                print("You climb the conveniently placed ladder to get back up to the ledge.")
                user_health -= 4
                if user_health <= 0 and "fairy" in items:
                    print("Your fairy revived you!")
                    user_health = 40
                    items.append("bottle")
                    items.remove("fairy")
                elif user_health <= 0:
                    break
            if action == 2:
                print("Returning to the main room. . .")
                user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed)
    return user_health, defeated_dragon

def shadow_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed):
    while True:
        if defeated_dragon == True:
            break
        elif user_health < 1:
            break
        action = idiot_proof("Do you want to jump the gap? \n1. Yes \n2. No \n", 1, 2)
        if action == 1: 
            if "boots" in items and "gem 7" not in items and jump_distance == 2:
                print("You leap across the enormous gap and land beside the ancient altar.\nResting upon its surface is a strange, nearly black fragment. Unlike the other treasures you've encountered, this one seems to absorb the light around it.\nAs you reach out and pick it up, the shadows across the chamber suddenly stretch toward you.\nFor a brief moment, your own shadow remains perfectly still while you move.\nYou quickly turn around, but nothing is there.\nThe fragment gives off a faint purple glow before settling into your hand.\nYou place it in your inventory, hoping that whatever strange magic it holds will prove useful.")
                items.append("gem 7")
            elif "boots" in items and "gem 7" in items and jump_distance == 2:
                print("You jump across, but there is nothing left to do here. You return to the other side.")
            else:
                print("You realize that the jump is much too far for you and you turn around and leave")
        else:
            print("You turn around and head back to the main room.")
        print("Returning to the main room. . .")
        user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed)
    return user_health, defeated_dragon

def spirit_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed):
    while True:
        if defeated_dragon == True:
            break
        elif user_health < 1:
            break
        if defeated_ghost or "gem 1" not in items or "gem 2" not in items or "gem 3" not in items or "gem 4" not in items or "gem 5" not in items or "gem 6" not in items or "gem 7" not in items:
            print("There is nothing to do in here right now")
        else:
            print("Dust begins to swirl around. It begings to glow with a dark purple light. \nNo, not light. Darkness. It seems to dispel the light itself. \nThe dust forms together bringing the form of a lost soul \nIts red eyes pierce through your soul, impossibly bright through the darkness of its body. \nOne arm stretches forward, one finger moves. Its challenging you to a fight.")
            defeated_ghost, user_health, items, dexterity_modifier = ghost_combat(user_health, items, dexterity_modifier)
            if user_health <= 0:
                defeated_ghost = False
                break
        user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed)
    return user_health, defeated_dragon

def main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed):
    """Runs the central room of the game"""
    while True:
        if defeated_dragon == True:
            break
        elif defeated_ghost and not defeated_dragon:
            print("The dragon becons you.")
            action = idiot_proof("Do you enter \n1. Yes\n2. No \n", 1, 2)
            if action == 1:
                defeated_dragon, user_health = dragon_combat(user_health, dexterity_modifier, strength_modifier)
                break
            else:
                pass
        elif user_health < 1:
            break
        action = idiot_proof("What would you like to do, \n1. Enter the forest room \n2. Enter the cave room \n3. Enter the electricity room \n4. Enter the castle room \n5. Enter the fire room \n6. Enter the water room \n7. Enter the shadow room \n8. Enter the spirit room \n9. Check the fireplace \n10. Check the table \n", 1, 10)
        if action == 1:
            print("You step into a strangely vibrant room. Three enormous trees stretch toward the ceiling, their branches disappearing into the darkness above.\nDespite being underground, sunlight seems to filter through the leaves. Something about this place feels unnatural.\nPerhaps there is something hidden among the branches.")
            user_health, defeated_dragon = forest_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed)
        elif action == 2:
            print("You enter a damp, rocky chamber. The walls are covered in cracks, and loose stones litter the floor.\nAcross the room, an enormous section of the wall has collapsed, leaving behind a mountain of rubble. Something seems to be buried beneath it.\nTo your left, a strange plant grows out of the stone floor. Its bright red petals pulse faintly, and a small explosive-looking bulb hangs from its center.\nYou have a feeling this plant might come in handy.", end=" ")
            user_health, defeated_dragon = cave_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed)
        elif action == 3:
            print("You enter a chamber illuminated by an enormous wall of crackling electricity. Blue sparks dance across the room, casting strange shadows against the stone walls.\nTwo strange tendrils stretch across the electrical barrier. They seem to be holding something, but the intense current makes approaching them impossible.\nJust before the barrier, three switches are embedded in the floor.\nTheir surfaces are worn, suggesting that someone has used them before.\nPerhaps there is a particular sequence that will bring the barrier down.")
            user_health, defeated_dragon = electricity_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed)
        elif action == 4:
            print("You step into a grand chamber with elegant wooden framing and enormous stained-glass windows. Despite its beauty, the room feels strangely cold.\nThree paintings hang along the walls. The first depicts a pale figure with hollow eyes, the third appears to have been damaged beyond recognition, and the third shows an empty landscape.\nAs you examine the paintings, you notice something moving inside the first one.\nA pair of eyes slowly opens.\nSomething is watching you.")
            user_health, defeated_dragon = castle_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed)
        elif action == 5:
            print("You enter an enormous chamber filled with towering stone pillars. Along the edges of the room, columns of fire shoot violently from the floor, illuminating the chamber with a deep orange glow.\nThe air is unbearably hot, and the stone beneath your feet feels warm.\nAt first glance, the room appears to be nothing more than a maze of pillars. However, as you approach the first few, a sudden wall of flames erupts between them.\nYou quickly step back.\nThere must be a safe path through this place, but finding it won't be easy.")
            user_health, defeated_dragon = fire_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed)
        elif action == 6:
            print("You enter a chamber dominated by a towering stone structure. Two narrow ledges stand on opposite sides of an enormous gap, with a deep pool of water far below.\nWater trickles down the walls, collecting in the pool beneath you. The sound echoes throughout the chamber.\nOn the opposite ledge, you spot something glimmering on a small stone altar.\nUnfortunately, the water level is far too low to reach it.\nPerhaps something elsewhere in the dungeon can help you raise the water.")
            user_health, defeated_dragon = water_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed)
        elif action == 7:
            print("You enter a chamber where the stone floor slopes gently upward. Strange shadows stretch across the ground, moving ever so slightly despite the absence of light.\nYou carefully make your way through the room, avoiding the unnatural darkness.\nEventually, you reach an enormous pit. Its opposite side is barely visible through the darkness, and the distance between the two ledges seems impossible to cross.\nA small altar rests on the other side.\nSomething glimmers atop it.\nYou might be able to reach it, but you'll need a way to cross the gap.")
            user_health, defeated_dragon = shadow_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed)
        elif action == 8:
            print("You step into a strangely quiet chamber. The walls are decorated with faded golden patterns, and a pale yellow light fills the room.\nSeveral ghostly figures drift aimlessly through the air. Unlike the spirits you might expect, these ones seem weak and withered, their forms slowly fading away.\nAt the far end of the chamber stands an empty stone pedestal.\nThe room feels different from the others. There is no obvious puzzle, no treasure, and no apparent way forward.\nYet something tells you this chamber is important.\nYou feel as though you are being watched.")
            user_health, defeated_dragon = spirit_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed)
        elif action == 9: 
            print("A strange blue flame flickers inside the fireplace. As you approach, the flames suddenly grow taller.\n\"Well, well! A visitor! It's been quite some time since I've seen one of you.\"\nThe fire crackles cheerfully.\n\"Don't look so surprised! I may be stuck in this fireplace, but that doesn't mean I can't help. If you're feeling lost, I can offer a few hints.\"\nThe flames briefly turn purple.\n\"Just... be careful where you wander. Not everything in this place wants you to leave.\"")
            action = idiot_proof("1. Ask for hints \n2. Refill bottles and health \n3. Leave \n", 1, 3)
            if action == 1:
                print("Put the letters in order, and the path shall be opened.")
                print("The switches in the electricity room are only unlocked with a code found in another room.")
                print("The Remnant's favorite number is 3")
            elif action == 2:
                print("Refilling. . .")
                user_health = 40
                for item in items:
                    if item == "bottle":
                        items.append("fairy")
                        items.remove("bottle")
        else:
            print("You walk up to the table. It has a note on it, it says: \nI - 4 \nI - 1 \nN - 3 \nG - 2 \nO - 6 \nV - 5 \nN - 8 \nR - 7")
    return user_health, defeated_dragon

def run_game(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed):
    """Runs the game"""
    while user_health > 0 and not defeated_dragon:
        print("You wander through a dense forest, surrounded by a thick blanket of mist. The trees seem to grow taller and darker with every step, and the silence is almost unsettling.\nEventually, you stumble upon an ancient stone entrance, partially hidden beneath tangled roots and overgrown vines. A narrow tunnel stretches into the darkness below.\nCuriosity gets the better of you. You take a deep breath and step inside.\nAs you approach the end of the tunnel, a low growl echoes behind you. . . ", end="")
        user_health, strength_modifier, items = wolf_combat(user_health, wolf_health, items, strength_modifier)
        if user_health <= 0:
            break
        else:
            print("Now, with the wolf dead, you enter the tunnel.")
            print("You emerge into an enormous underground chamber. At its center stands an ancient stone table, covered in strange markings and faded inscriptions.\nAlong one wall rests an unusual fireplace, its flames burning a brilliant shade of blue. Despite the absence of wood, the fire never seems to weaken.\nEight enormous doorways surround the chamber, each marked with a different symbol. A tree, a cave, a lightning bolt, a castle, a flame, a water droplet, a dark orb, and a mysterious purple spirit.\nBehind you, the entrance suddenly slams shut.\nHeavy chains emerge from the corners of the enormous door, stretching toward its center. They twist together before melting into a massive padlock.\nYou approach it, but there is no keyhole you recognize.\nWhatever this place is, you are trapped until you discover how to escape.")
            user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed)
    if user_health <= 0:
        print("You died")
    else:
        print("Congratulations, you won!")

while True:
    run_game(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolf_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count, type_speed)
    play_again = idiot_proof("Do you want to play again? \n1. Yes \n2. No \n", 1, 2)
    if play_again == 1:
        bomb_count = 0
        died = False
        user_health = 40
        jump_distance = 1
        strength_modifier = 0
        dexterity_modifier = 0
        user_defence = 15
        wolf_health = 16
        items = ["bottle", "fairy"]
        notes = ["wolf weaknesses: Simple creature, 15 health"]
        ice_trap = True
        defeated_ghost = False
        defeated_dragon = False
        clear_terminal()
    else:
        break