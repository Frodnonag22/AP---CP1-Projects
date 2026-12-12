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
        if 6 <= random.randint(1, 20) + strength_modifier:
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
    """Runs the fight against the ghost"""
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
            print("You killed the ghost! Its screams fade as it slowly shrivels and reveals a large red gem. It must be a key shard.")
            defeated_ghost = True
            dexterity_modifier += 3
            items.append("hammer")
        elif user_health <= 0 and "fairy" in items:
            print("Your fairy has saved you, you are back at full health")
            print("The ghost split into 6 again, which one do you hit 1-6: ", end="")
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
            print("The dragon's head falls from the sky, shattering on impact. The dust gathers to form a large key. you pick it up.")
            items.append("Large key")
        else:
            if dragon_location%2 == 0:
                print("The dragon launches into the air!")
            elif dragon_location%2 == 1:
                print("The dragon lunges to the floor")
    return defeated_dragon, user_health

def forest_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count):
    while True:
        if defeated_dragon == True:
            break
        elif user_health < 1:
            break
        action = idiot_proof("Do you \n1. Climb the first tree \n2. Climb the second tree, \n3. Climb the third tree \n4. Return to the main room ", 1, 4)
        if action == 1:
            if "key shard 1" not in items:
                print("You climb the tree and find a key shard. You pick it up!")
                items.append("key shard 1")
            else: 
                print("You climb the tree and find nothing")
        elif action == 2:
            if ice_trap:
                print("You found what looks like a key shard.")
                action = idiot_proof("Do you pick it up \n1. Yes \n2. No", 1, 2)
                if action == 1:
                    user_health -= 4
                    print("It was an ice trap. You take 4 damage")
                    ice_trap = False
                else: 
                    print("You didn't pick it up")
            else:
                print("You climb the tree and find nothing but a black spot where the false key had been")
        elif action == 3:
            print("There is a carving into the top of the tree. It says 2-3-1. . . You wonder what it means.")
        else:
            user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count)
    return user_health, defeated_dragon

def cave_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count):
    while True:
        if defeated_dragon == True:
            break
        elif user_health < 1:
            break
        action = idiot_proof("Do you \n1. Pick up the bomb \n2. Inspect the collapse \n3. Return to the main room ", 1, 3)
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
                if "key shard 2" not in items:
                    items.remove("bomb")
                    print("The wall blows up, and you can see a box and a hole in the ground. you push the box into the hole. It drops the key shard into your hand from the ceiling. You begin to walk away, when the ceiling collapses again, making more rubble")
                    items.append("key shard 2")
                    bomb_count -= 1
                else:
                    items.remove("bomb")
                    print("The wall blows up, and everything is exacly how you left it.")
                    bomb_count -= 1
            else:
                print("Maybe if you had a bomb, you could blow this up.")
        else:
            user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count)
    return user_health, defeated_dragon

def electricity_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count):
    while True:
        if defeated_dragon == True:
            break
        elif user_health < 1:
            break
        action = idiot_proof("What do you do \n1. Check the swiches \n2. Return to the main room ", 1, 2)
        if "key shard 3" not in items and action == 1:
            switch_order = idiot_proof("What order do you want to hit the switches (ex: 123)", 123, 321)
            if switch_order == 231:
                print("The wall of electricity disappears. The two tendrils shrivel. You collect the items they drop. One is a key shard, the other is a strange pair of boots. You put them on. Your jump height doubles.")
                jump_distance = 2
                items.append("key shard 3")
                items.append("boots")
                print("Returning to the main room. . .")
                user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count)
            else:
                "That was not the correct switch order"
        else:
            print("Returning to main room")
            user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count)
    return user_health, defeated_dragon

def castle_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count):
    while True:
        if defeated_dragon == True:
            break
        elif user_health < 1:
            break
        if "key shard 4" not in items:
            print("There's a trio of paintings on the walls here. The first one has a ghost on it.")
            ghost_action = idiot_proof("Which painting do you want to hit? 1, 2, or 3: ", 1, 3)
            if ghost_action == 1:
                print("You nail the ghost in the center of its face. It screams and runs to the third painting on the wall")
                ghost_action = idiot_proof("Which paining do you hit? 1, 2, or 3: ", 1, 3)
                if ghost_action == 3:
                    print("You hit the ghost in the middle of it's chest. It panics and runs to the only painting left on the wall")
                    ghost_action = idiot_proof("Which paining do you hit? 1, 2, or 3: ", 1, 3)
                    if ghost_action == 2: 
                        print("You hit the ghost one more time. The painting falls to the floor. It begins to burn with an eerie purple flame. You see the key shard emerging from the base of the painting. You go over and pick it up. \nOnce you had grabbed it, you returned to the main room")
                        items.append("key shard 4")
                        user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count)
                    else:
                        print("You fired towards the wrong painting. Something suddenly flashes white, blinding you. Once you awaken, you realize the room has reset.")
                else:
                    print("You fired towards the wrong painting. Something suddenly flashes white, blinding you. Once you awaken, you realize the room has reset.")
            else:
                print("You fired towards the wrong painting. Something suddenly flashes white, blinding you. Once you awaken, you realize the room has reset.")

        else:
            print("This room is completely empty now")
            user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count)
    return user_health, defeated_dragon

def fire_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count):
    while True:
        if defeated_dragon == True:
            break
        elif user_health < 1:
            break
        if "key shard 5" not in items:
            while True:
                if defeated_dragon == True:
                    break
                action = idiot_proof("Do you \n1. Return to the main room \n2. Go through the invisible maze ", 1, 2)
                if action == 2:
                    print("There are numbers on the floor, if the letter aligns with the code, choose it.")
                    print("If you hit the wrong one, you will be lifted by the Hand of Suffering back to the start of the mini-maze")
                    direction = idiot_proof("You walk up to the first path. There are 3 letters, choose one: \n1. F \n2. H \n3. V ", 1, 3)
                    if direction == 3:
                        direction = idiot_proof("You walk up to the second path. There are 3 letters, choose one: \n1. W \n2. O \n3. P ", 1, 3)
                        if direction == 2:
                            direction = idiot_proof("You walk up to the third path. There are 3 letters, choose one: \n1. L \n2. F \n3. E ", 1, 3)
                            if direction == 1:
                                direction = idiot_proof("You walk up to the fourth path. There are 3 letters, choose one: \n1. N \n2. I \n3. V ", 1, 3)
                                if direction == 3:
                                    direction = idiot_proof("You walk up to the fifth path. There are 3 letters, choose one: \n1. A \n2. S \n3. P ", 1, 3)
                                    if direction == 1:
                                        direction = idiot_proof("You walk up to the sixth path. There are 3 letters, choose one: \n1. W \n2. G \n3. Q ", 1, 3)
                                        if direction == 2:
                                            direction = idiot_proof("You walk up to the seventh path. There are 3 letters, choose one: \n1. I \n2. J \n3. P ", 1, 3)
                                            if direction == 1:
                                                direction = idiot_proof("You walk up to the eighth path. There are 3 letters, choose one: \n1. R \n2. F \n3. A ", 1, 3)
                                                if direction == 3 and "key shard 5" not in items:
                                                    print("You finally hit the end of the maze. You pick up the key shard that is at the end of the maze. \nYou return to the maze entrance.")
                                                    items.append("key shard 5")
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
                    user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count)
        else:
            print("There's nothing left to do here. \nReturning to main room")
            user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count)
    return user_health, defeated_dragon

def water_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count):
    while True:
        if defeated_dragon == True:
            break
        elif user_health < 1:
            break
        if "key shard 6" in items:
            print("There is nothing left to do in here. Returning to the main room. . .")
            user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count)
        elif "key shard 1" and "key shard 2" and "key shard 4" and "key shard 7" in items:
            print("The water level begins to rise. It fills the area enough to get the key shard in here. You swim across the gap and grab the key. You quickly swim back across to avoid the water level dropping on you.")
            items.append("key shard 6")
        else:
            print("The water level is not high enough for you to get across. Do you want to try to jump the gap though")
            action = idiot_proof("1. yes \n2. no ", 1, 2)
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
                user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count)
    return user_health, defeated_dragon

def shadow_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count):
    while True:
        if defeated_dragon == True:
            break
        elif user_health < 1:
            break
        action = idiot_proof("Do you want to jump the gap? \n1. Yes \n2. No ", 1, 2)
        if action == 1: 
            if "boots" in items and "key shard 7" not in items and jump_distance == 2:
                print("You jump the gap easily. You land almost perfectly to grab the key shard off the altar. \nYou jump back across and go back to the main room in search for more keys.")
                items.append("key shard 7")
            elif "boots" in items and "key shard 7" in items and jump_distance == 2:
                print("You jump across, but there is nothing left to do here. you return to the other side.")
            else:
                print("You realize that the jump is much too far for you and you turn around and leave")
        else:
            print("You turn around and head back to the main room.")
        print("Returning to the main room. . .")
        user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count)
    return user_health, defeated_dragon

def spirit_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count):
    while True:
        if defeated_dragon == True:
            break
        elif user_health < 1:
            break
        if defeated_ghost or "key shard 1" not in items or "key shard 2" not in items or "key shard 3" not in items or "key shard 4" not in items or "key shard 5" not in items or "key shard 6" not in items or "key shard 7" not in items:
            print("There is nothing to do in here right now")
        else:
            print("Suddenly a ghost appeared. It has a purple color and bright red eyes. It seems to be challenging you to a fight.")
            defeated_ghost, user_health, items, dexterity_modifier = ghost_combat(user_health, items, dexterity_modifier)
            if user_health <= 0:
                defeated_ghost = False
                break
            print("With the newly aquired key shard, you return to the main room.")
        user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count)
    return user_health, defeated_dragon

def main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count):
    """Runs the central room of the game"""
    while True:
        if defeated_dragon == True:
            break
        elif defeated_ghost and not defeated_dragon:
            print("A large door suddenly appears opposite of the larger door. 8 large peices, shaped perfectly for your key shards. You put the keys in and the door opens to reveal a large open area. When the dragon lunges from the lava pool in the middle")
            defeated_dragon, user_health = dragon_combat(user_health, dexterity_modifier, strength_modifier)
            break
        elif user_health < 1:
            break
        print("")
        action = int(idiot_proof("What would you like to do, \n1. Enter the forest room \n2. Enter the cave room \n3. Enter the electricity room \n4. Enter the castle room \n5. Enter the fire room \n6. Enter the water room \n7. Enter the shadow room \n8. Enter the spirit room \n9. Check the fireplace \n10. Check the table \n", 1, 10))
        if action == 1:
            print("You enter a very green room with 3 large trees inside. Each of them are climbable.")
            user_health, defeated_dragon = forest_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count)
        elif action == 2:
            print("You enter the room and see a collapsed wall across the room and a bomb flower to your left.", end=" ")
            user_health, defeated_dragon = cave_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count)
        elif action == 3:
            print("There are 2 tendrils across a wall of electricity. If you could get past, you might be able to do something. There are also 3 switches just before the wall of electricity.")
            user_health, defeated_dragon = electricity_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count)
        elif action == 4:
            print("You enter a vast room with wooden framing and many stained glass windows.")
            user_health, defeated_dragon = castle_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count)
        elif action == 5:
            print("You enter a strange room. Along the edges, fire is spewed out in a column of flames. There are also a lot of random columns in the room. you approach two and a wall of flame appears.")
            user_health, defeated_dragon = fire_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count)
        elif action == 6:
            print("You see a tall tower in front of you with a gap between the two ledges. You look down the pit between the two, and see a small pool of water.")
            user_health, defeated_dragon = water_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count)
        elif action == 7:
            print("There is a subtle slope upwards in this room. Strange shadows lie on the floor. you carefully avoid them. \nYou reach a large pit far too long for any normal person to cross.")
            user_health, defeated_dragon = shadow_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count)
        elif action == 8:
            print("You enter a room with a subtle yellow color on the walls. Ghosts are shrivelling up. The room is completely empty.")
            user_health, defeated_dragon = spirit_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count)
        elif action == 9: 
            print("You check the fireplace. The red ice around it is slowly melting.")
            print("The fireplace then speaks.")
            print("\"Hello there, I am the blue fire, hows it going? You can ask for hints here\"")
            action = idiot_proof("1. Ask for hints \n2. Refill bottles and health \n3. Leave ", 1, 3)
            if action == 1:
                print("Put the letters in order, and the path shall be opened.")
                print("The switches in the electricity room are only unlocked with a code forund in another room.")
                print("Meg's favorite number is 3")
            elif action == 2:
                user_health = 40
                for item in items:
                    if item == "bottle":
                        items.append("fairy")
                        items.remove("bottle")
        else:
            print("You walk up to the table. It has a note on it, it says: \nV - 4 \nV - 1 \nL - 3 \nO - 2 \nG - 5 \nA - 5 \nA - 8 \nI - 7")
    return user_health, defeated_dragon

def run_game(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count):
    """Runs the game"""
    while user_health > 0 and not defeated_dragon:
        print("You are walking through a thick forest with mist surrounding you. You approach a tunnel that leads to a large underground room. As you aproach, ", end="")
        user_health, strength_modifier, items = wolfos_combat(user_health, wolfos_health, items, strength_modifier)
        if user_health <= 0:
            break
        else:
            print("Now, with the wolfos dead, you enter the tunnel.")
            print("You enter the room and see a table in the middle, a strange blue fireplace on the wall and 8 diferent doors.")
            print("The entrance slams shut behind you. You turn around to see chains coming from each corner towards the center of the large door.")
            print("The chains connect in the center and begin to melt into a large padlock that can only be unlocked with a specific key.")
            print("You take a second look around the room. You see that the 8 different doors each have an emblem above them.")
            print("The first with a tree \nThe second with a cave \nThe third with a lightning bolt \nThe fourth with a castle \nThe fifth with a fire \nThe sixth with a water droplet \nThe seventh with a dark orb \nThe eighth with a dark purple ghost")
            user_health, defeated_dragon = main_room(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count)
    if user_health <= 0:
        print("You died")
    else:
        print("Congratulations, you won!")

while True:
    run_game(user_health, jump_distance, strength_modifier, dexterity_modifier, user_defence, wolfos_health, items, notes, ice_trap, defeated_ghost, defeated_dragon, bomb_count)
    play_again = idiot_proof("Do you want to play again? \n1. Yes \n2. No ", 1, 2)
    if play_again == 1:
        bomb_count = 0
        died = False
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
    else:
        break