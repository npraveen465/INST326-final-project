# INST326 Final Project - Mystery Game

## Purpose of Each File

* **`README.md`**: Documentation explaining repository structure, setup and execution instructions, user gameplay guide, annotated bibliography, and the team attribution table.
* **`Mystery_Game.py`**: Main Python program containing the core game logic, classes, and functions
* **`Game.json`**: External data file storing

---

## How to Run the Program

1. Ensure **Python 3.10+** is install on your machine
2. Open **Terminal** (macOS/Linux) and navigate to the project directory:
   '''bash
   cd path/to/INST326-final-project
3. Make sure the Mystery_Game.py and Game.json files are in the same folder.
4. Make sure to set the current directory to the folder holding the two files
5. Run python Mystery_Game.py to start the game, with an optional story scenes JSON filepath as a command-line argument (default is Game.json)

## How to Use the Program & Interpret Output
1. When the program starts, the player is given a screen indicating that they entered the dark castle
2. The player will be given two choices of rooms in the castle to explore. They need to enter 1 or 2, depending on their choice.
3. Invalid inputs will result in the player repeating their inputs until they give a valid one.
4. Once the input is validated, the game will display a mini description of the lore of the room and that the player found something in the room.
5. The something in the room can be a weapon or item for which the player will be prompted to input a number between and including 0,1, 1, and 2.
6. Likewise, there will be input validation and the player will be asked again to input one of those 3 numbers.
7. The display inventory will show the weapons' quantity, weapon damage, items, items' quantity, and item functions such as "Strength Potion": "Gives an extra 20 damage for next attack". 
8. After the player has decided on the random weapon/item, they will be prompted again to pick a different room with a display of their current inventory so players can see what they currently have.
9. The selection of rooms and items/weapons will repeat 4 times in total before the boss battle of the enemy called the Corrupted Guard.
10. When the boss battle starts, the player will be asked to input an A for Attack or U to use an item. If the input is invalid, in this phase it will result in an automatic attack.
11. The attack of the player will automatically be the weapon with the most serious damage, so there is no other input other than the A for Attack.
12. If the input is a U, the player is required to spell out the name of the item to use it. If the player misspells the item name or enters invalid input, they will miss their turn, and the boss will deal free damage.
13. The player will go through this process until either the boss or the player has died in the battle.
14. The game will end by indicating the number of rounds it took the boss to take down the player or vise versa.
15. The game program will finally ask if the player will like to restart the game from zero or quit playing it.
16. This will require the player to indicate a 1 or 2 for their decision
17. If the player decides to restart, the player will start again with zero items and zero weapons and pick room 1. Also with a message that they restarted the game.
18. If the player quits, the game will display "Quit Game" and what items/weapons and the health the player had left. 

---

## Attribution
| Method/function          | Primary author                   | Techniques demonstrated |
| ---                      | ---                              | --- |
| `addto_inventory`        | Biruk Sibani                     | use of json.dumps(), json.loads(), json.dump(), or json.load() |
| `view_weapons_and_items` | Gabriel Castillo                 | Sequence unpacking |
| `display_inventory`      | Gabriel Castillo                 | f-strings containing expressions |
| `simulate_boss_battle`   | Nakul Praveen                    | use of a key function with `max()` |
| `calculate_player_attack`| Nakul Praveen                    | comprehensions or generator expressions |
| `reset_endings`          | Josiah Beaubrun                  | conditional expressions ; set operations |
| `story_info`             | Corvidae Luz Dulcey Opina Nguyen | optional parameters and/or keyword arguments |
| `parse_args`             | Biruk Sibani                     | `ArgumentParser` class from the argparse module |
| `main`                   | Gabriel Castillo                 | `with` statement |
