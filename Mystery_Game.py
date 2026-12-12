import random
import copy
import json
import sys
from Items import Weapon, Item
from argparse import ArgumentParser

inventory = {}
current_room_boss = "Corrupted Guard"

WEAPONS = [
    ("Great Sword", 50),
    ("Dagger", 10),
    ("Sword", 30),
    ("Iron Mace", 40),
    ("Axe", 20),
    ("Throwing Knife", 10),
    ("Slingshot", 20),
    ("Bow", 30),
    ("Long Bow", 40),
    ("Crossbow", 50)    
]
WEPCOUNT = len(WEAPONS)

ITEMS = [
    ("Health Potion", 40, "Restores 40 health points"),
    ("Strength Potion", 20, "Gives an extra 20 damage for next attack"),
    ("Steak", 30, "A good source of protein restores 30 health points and grants 10 more damage"),
    ("Apple", 10, "Restores 10 health points")
]
ITEMCOUNT = len(ITEMS)

def addto_inventory(inventory, options):
    """
    Generates a random list of weapons and items for player to choose one to 
    add to inventory. Always generates atleast one weapon choice
    
    Args: 
        inventory(dict): A dictionary with item or weapon names as keys and
        their quantities as values
        
        options(int): The number of random choices displayed to the player
        
    Side Effects:
        Displays what weapons and items the player can choose from. Modifies
        inventory dictionary by adding player choice item or weapon to said
        dictionary and updating quantity if said choice is already present.
        
    Raises:
        ValueError if player choice is a negative integer, outside of option
        choice integer range, or not an integer
    """
    
    rand = random.randint(0,WEPCOUNT-1)
    listChoice = [Weapon(WEAPONS[rand][0], WEAPONS[rand][1])]
    display_options = "0: " + str(listChoice[0]) + ". "
    i = 1
    
    while i < (options):
        if(random.randint(0,1) == 0):
            rand = random.randint(0,WEPCOUNT-1)
            listChoice.append(Weapon(WEAPONS[rand][0], WEAPONS[rand][1]))
            display_options = display_options + f"{i}: {str(listChoice[i])}. "
            
        else:
            rand = random.randint(0,ITEMCOUNT-1)
            listChoice.append(Item(ITEMS[rand][0], ITEMS[rand][1], ITEMS[rand][2]))
            display_options = display_options + f"{i}: {str(listChoice[i])}. "
        
        i += 1
            
    player_choice = input(f"Pick an item or weapon by inputting its number: {display_options}")
    while True:
        if player_choice.isdigit():
            player_choice = int(player_choice)
        else:
            print("You must input a valid choice number.")
            player_choice = input("Pick an item or weapon by inputting its number: ")
            continue
        
        
        
        if 0 <= player_choice < options:
            addition = str(listChoice[player_choice])
            if addition in inventory:
                inventory[addition] = (inventory[addition] + 1)
            else:
                inventory[addition] = 1
                
            print(f"You collected: {addition}")
            break
            
        else:
            print("You must input a valid choice number.")
            player_choice = input("Pick an item or weapon by inputting its number: ")

def view_weapons_and_items(inventory):
    """ Records the weapons and items the player is currently holding
    

    Args:
        inventory(dict): A dictionary holding item or weapon names as its key
        and quantity as its value

    Returns:
        Tuple: A tuple containing two dictionaries:
        
        weapon_damage (dict) = A dictionary that holds the weapon name, 
        the quantity of the weapon, and the weapon damage output.
        
        items_available (dict) = A dictionary that holds item name,
        quantity of the item, and the description of the item. 
    """
    weapon_saved = {}
    items_avaliable= {}
    
    # TODO GET RID OF THIS DICT AND THE ITEM DESCRIPTION DICT AND REPLACE THEM WITH THE NOW CREATED OBJECTS
    weapon_stats = {
        "Great Sword": 50,
        "Dagger": 10,
        "Sword": 30,
        "Iron Mace": 40,
        "Axe": 20,
        "Throwing Knife": 10,
        "Slingshot": 20,
        "Bow":30,
        "Long Bow": 40,
        "Crossbow": 50    
    }
    
    item_description = {
        "Health Potion": "Restores 40 health points",
        "Strength Potion": "Gives an extra 20 damage for next attack",
        "Steak": "A good source of protein restores 30 health points and grants 10 more damage",
        "Apple": "Restores 10 health points"
           
    }
    
    for item, quantity in inventory.items():
        
        if quantity <= 0:
            continue
        
        if item in weapon_stats:
            
            weapon_saved[item] = {
                "Quantity": quantity,
                "Damage": weapon_stats[item] 
            }
            
        elif item in item_description:
            items_avaliable[item] = {
                "Quantity": quantity,
                "Description": item_description[item]
            }
        
    return weapon_saved, items_avaliable

def display_inventory(inventory):
    """Displays the inventory of the player of weapons and items
    
        Args:
            inventory (dict): A dictonary that holds the player's weapons and items
            
        Side Effects:
            Prints the player's weapon quantity and damage while as well
        prints the player's items that they are holding and what each item does. Will
        also display no items or weapons if none in inventory. 
    """
    weapons_saved,items_avaliable = view_weapons_and_items(inventory)
    print("\n========== YOUR INVENTORY ==========")
    print("\n WEAPONS:")
    
    if weapons_saved:
        for weapon,detail in weapons_saved.items():
            print(f"{weapon} | Quantity: {detail['Quantity']}")
            print(f"Damage: {detail['Damage']}")
    else:
        print("You currently have no weapons!")
    
    print("\nITEMS:")
    
    if items_avaliable:
        for item, detail in items_avaliable.items():
            print(F"{item} | Quantity: {detail['Quantity']}")
            print(f"| {detail['Description']}")
    else:
        print('You have no items!')
        
    print("=========================================")
            

def calculate_player_attack(inventory, weapon_damage, damage_buff=0, base_attack=5):
    """Calculates the player's attack damage and selects their strongest available weapon.

    Args:
        inventory (dict): Dictionary mapping item/weapon names (str) to quantities (int).
        weapon_damage (dict): Dictionary mapping weapon names (str) to damage values (int).
        damage_buff (int, optional): Bonus damage from active consumables. Defaults to 0.
        base_attack (int, optional): Unarmed damage if no weapons are owned. Defaults to 5.

    Returns:
        tuple: A (damage, weapon_used) pair where damage is an int and weapon_used is a str.
    """
    owned_weapons = [w for w, qty in inventory.items() if w in weapon_damage and qty > 0]
    if owned_weapons:
        best_weapon = max(owned_weapons, key=lambda w: weapon_damage[w])
        return weapon_damage[best_weapon] + damage_buff, best_weapon
    return base_attack + damage_buff, "fists"


def simulate_boss_battle(boss_stats, player_stats, inventory):
    """Simulates a battle between the player and a specific boss looked up from the dictionary.

    Args:
        boss_stats (dict): Dictionary mapping boss names (str) to their attribute dictionaries 
                           (e.g., {'Corrupted Guard': {'health': 70, 'attack': 12}}).
        player_stats (dict): Dictionary containing player attributes (e.g., 'name', 'health', 'base_attack').
        inventory (dict): Dictionary mapping item/weapon names (str) to their quantities (int)
            currently held by the player (e.g., {'Health Potion': 2, 'Sword': 1})

    Side Effects:
        - Modifies the player's health in player_stats.
        - Modifies the selected boss's health inside boss_stats.
        - Decrements quantities of used consumable items in the inventory dictionary 
          (and removes keys when depleted).
        - Prints the battle logs to keep track of who is winning.

    Returns:
        dict: A summary of the battle outcome, including 'boss_fought', 'winner',
            'turns_taken', 'remaining_player_health', and 'remaining_boss_health'.
    """
    boss_name = current_room_boss
    if boss_name not in boss_stats:
        print(f"Error: Boss '{boss_name}' not found in database!")
        return None

    current_boss = boss_stats[boss_name]
    if current_boss["health"] <= 0:
        print(f"{boss_name} has already been defeated!")
        return None

    weapon_damage = {
        "Great Sword": 50, "Dagger": 10, "Sword": 30, "Iron Mace": 40,
        "Axe": 20, "Throwing Knife": 10, "Slingshot": 20, "Bow": 30,
        "Long Bow": 40, "Crossbow": 50
    }
    
    consumables = {
        "Health Potion": {"heal": 40, "buff": 0},
        "Apple": {"heal": 10, "buff": 0},
        "Steak": {"heal": 30, "buff": 10},
        "Strength Potion": {"heal": 0, "buff": 20}
    }

    turns = 0
    damage_buff = 0
    player_name = player_stats.get("name", "The Player")

    print(f"\n=== BATTLE START: {player_name} vs. {boss_name} ===")

    while player_stats["health"] > 0 and current_boss["health"] > 0:
        turns += 1
        print(f"\n--- Turn {turns} ---")
        print(f"{player_name} HP: {player_stats['health']} | {boss_name} HP: {current_boss['health']}")

        # --- PLAYER'S TURN ---
        action = input("Choose an action ([A]ttack or [U]se Item): ").strip().lower()

        if action == "u":
            usable_items = {
                item: qty for item, qty in inventory.items()
                if item in consumables and qty > 0
            }
            if not usable_items:
                print("You have no usable items! You lose your turn fumbling through your bag.")
            else:
                formatted_items = [f"{item} (x{qty})" for item, qty in usable_items.items()]
                print(f"Usable items: {', '.join(formatted_items)}")
                chosen_item = input("Type the exact name of the item to use: ").strip()

                if chosen_item in usable_items:
                    effect = consumables[chosen_item]
                    if effect["heal"] > 0:
                        player_stats["health"] += effect["heal"]
                        print(f"Used {chosen_item}! Restored {effect['heal']} HP.")
                    if effect["buff"] > 0:
                        damage_buff += effect["buff"]
                        print(f"Used {chosen_item}! Next attack gains +{effect['buff']} damage.")

                    inventory[chosen_item] -= 1
                    if inventory[chosen_item] <= 0:
                        inventory.pop(chosen_item)
                else:
                    print("Invalid item name. Turn wasted!")

        else:
            dmg, weapon_used = calculate_player_attack(
                inventory,
                weapon_damage,
                damage_buff,
                player_stats.get("base_attack", 5)
            )
            damage_buff = 0
            current_boss["health"] = max(0, current_boss["health"] - dmg)
            print(f"{player_name} attacks {boss_name} with {weapon_used} for {dmg} damage!")

            if current_boss["health"] <= 0:
                break

        boss_dmg = max(1, current_boss["attack"] + random.randint(-5, 5))
        player_stats["health"] = max(0, player_stats["health"] - boss_dmg)
        print(f"{boss_name} strikes back for {boss_dmg} damage!")

    winner = player_name if player_stats["health"] > 0 else boss_name
    print(f"\n=== BATTLE OVER: {winner} wins in {turns} turns! ===")

    return {
        "boss_fought": boss_name,
        "winner": winner,
        "turns_taken": turns,
        "remaining_player_health": player_stats["health"],
        "remaining_boss_health": current_boss["health"]
    }
    

def reset_endings(player_input, player_stats,boss_stats,inventory, checkpoint, endings):
    """Handle resets and endings of the game. 

    Args:
        player_input(int): Player input for when they want to prematurely exit a scenario or option. 
        player_stats(dict): The player's current stats ('name', 'health', 'base_attack')
        inventory (dict): The player's current inventory.
        boss_stats (dict): Boss names assigned to their attribute dictionaries. 
        checkpoint (dict): A saved place with the keys "player_stats", "inventory", and "boss_stats", taken before 
            an option or at the start of the game. 
        endings (dict): Assigns an ending name to its text. {"quit": "..."}.

    Side Effects:
        - Resets all player information back to the checkpoint.
        - Shows ending results.

    Returns:
        None

    Raises:
        ValueError: If player_input is not 1 or 2. 
    """

    required_keys = {"player_stats", "inventory", "boss_stats"}
    missing_keys = required_keys - set(checkpoint)    
    if missing_keys:
        raise ValueError(f"Checkpoint is missing: {sorted(missing_keys)}")

    if player_input == 1:
        player_stats.clear()
        player_stats.update(copy.deepcopy(checkpoint["player_stats"]))

        boss_stats.clear()
        boss_stats.update(copy.deepcopy(checkpoint["boss_stats"]))

        saved_inventory = copy.deepcopy(checkpoint["inventory"])
        if isinstance(inventory, list):
            inventory[:] = saved_inventory
        else:
            inventory.clear()
            inventory.update(saved_inventory)

        print(endings.get("reset", "Your progress has been reset."))

    elif player_input == 2:
        outcome = "Victory" if player_stats.get("health", 0) > 0 else "Defeat"  
        print(endings.get("quit", "You have left the adventure."))
        print(f"Result: {outcome}")
        print(f"Health remaining: {player_stats.get('health', 0)}")
        print(f"Items held: {list(inventory.keys())}")

    else:
        raise ValueError("Invalid input.")

def story_info(choice, scene, item=True):
    """Show the relevant story information and option scenarios
    Args:
        - choice (int): Will take player input for which option they take
        - scene (dict): Will take scenario information from a dict of str lists with int keys
        - item  (bool): whether to offer the player an item; defaults to True
    Side Effects:
        - Show story text on the screen as a string
        - Show scenario text on the screen as a string
    Returns:
        - Nothing
    Exceptions:
        - Call invalid value input exceptions when the player puts an invalid
          choice for an option
    """

    # Error handling for invalid input
    if choice not in scene:
        raise ValueError(f"Choice must be one of {sorted(scene)}")
    
    for line in scene[choice]:
        print(line)
    
    if item:
        print(f"\nYou discovered an item in the room!")
        addto_inventory(inventory,3)

def parse_args(argslist):
    """Parse command-line Arguments
    Expects a single argument with the filepath of a JSON story file
    Args:
        argslist(list of str): arguments from command-line
    Returns:
        dict(int key, str list): A dict of story scene information as 
        string lists with keys from JSON input file, or default
        GAME.json
    """
    parser = ArgumentParser()
    parser.add_argument("filename", nargs="?", default="Game.json", help="path to JSON story file")
    args = parser.parse_args(argslist)
    with open(args.filename,"r",encoding="utf-8") as f:
        story = json.load(f)
    story = {key: val for key, val in story.items()}
    return story


def main():
    global inventory, current_room_boss
    args = parse_args(sys.argv[1:])
    while True:
        inventory = {}
        current_room_boss = "Corrupted Guard"
        player_stats = {
            "name": "The Hero",
            "health": 100   
        }
        boss_stats = {
            "Corrupted Guard":{
                "health": 130,
                "attack": 30
            }
        }
        checkpoint = {
            "player_stats": copy.deepcopy(player_stats),
            "inventory": copy.deepcopy(inventory),
            "boss_stats": copy.deepcopy(boss_stats)
        }
        endings = {
            "reset": "You have restarted the game",
            "quit": "You have left the adventure."
        }

        story_scenes = args["scenes"]
        
        for scene in story_scenes:
            print("\n ========== YOU ENTERED THE DARK CASTLE ==========")
            print("Please choose a room:")
            
            for number, room in scene.items():
                print(number +". "+ room[0])
            
            choice = input("Enter the number of choice for your room: ")
            
            while choice not in scene:
                print("Invalid choice! Please choose 1 or 2.")
                choice = input("Enter your choice: ")
            room_scene = {
                1: [scene["1"][1]],
                2: [scene["2"][1]]
                }
            story_info(int(choice), room_scene)
            display_inventory(inventory)
            
        

        print("\nThe Corrupted Guard appears!")
        simulate_boss_battle(boss_stats,player_stats,inventory)
        
        print("\n1. Reset game")
        print("2. Quit game")
        
        choice_end = input("Choose: ")
        while not choice_end.isdigit():
            choice_end = input("Choose an Integer: ")
        choice_end = int(choice_end)
        
        if choice_end == 1:
            reset_endings(choice_end, player_stats, boss_stats, inventory, checkpoint, endings)
            continue
        elif choice_end == 2:
             reset_endings(choice_end, player_stats, boss_stats, inventory, checkpoint, endings)
             break

if __name__== "__main__":
    main()

    

