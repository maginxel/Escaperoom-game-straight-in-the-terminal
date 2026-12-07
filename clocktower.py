"""
The Clocktower
Computer Science 11 Final Project

A text adventure in a sealed clocktower. Explore twelve rooms, collect
items, restart the clock, and escape to the roof.

Commands:
    go <direction>   move north, south, east, or west
    take <item>      pick up an item
    use <item>       use or read an item
    inventory        list what you are carrying
    map              draw the building map
    look             describe the current room again
    help             show the rules
    quit             stop playing
"""

# ---------------------------------------------------------------
# Variables
# ---------------------------------------------------------------

# The building. Each inner list is one row of the map.
grid = [
    ["tower", "roof", "observatory", "vault"],
    ["hall", "library", "foyer", "garden"],
    ["boiler", "tunnel", "cellar", "kitchen"]
]

row = 1
col = 2
location = grid[row][col]

inventory = []
visited = [location]
installed = []

# Items that exist in the game.
item_names = ["key", "note", "lantern", "cog", "spring", "pendulum", "oil", "coin", "photo", "bread"]

# Story flags.
cabinet_open = False
tower_open = False
vault_open = False
clock_fixed = False
escaped = False

vault_code = 1847


# ---------------------------------------------------------------
# Room art
# ---------------------------------------------------------------

def show_art(room):
    # Print the ASCII art for one room.
    if room == "foyer":
        print("   ______________________")
        print("  |  __________________  |")
        print("  | |                  | |")
        print("  | |       FOYER      | |")
        print("  | |__________________| |")
        print("  |______________________|")
    elif room == "hall":
        print("  |==|=====|=====|====|==|")
        print("  |  |     |     |    |  |")
        print("  |  |     |     |    |  |")
        print("  |==|=====|=====|====|==|")
    elif room == "library":
        print("   _______________________")
        print("  |  |  |  |  |  |  |  |  |")
        print("  |__|__|__|__|__|__|__|__|")
        print("  |  |  |  |  |  |  |  |  |")
        print("  |__|__|__|__|__|__|__|__|")
    elif room == "garden":
        print("        \\ | /")
        print("      ___\\|/___")
        print("     /         \\")
        print("    |    ( )    |")
        print("     \\___/ \\___/")
        print("       ~~~ ~~~")
    elif room == "observatory":
        print("        .-\"\"\"-.")
        print("      .'       '.")
        print("     /           \\")
        print("    |    _____    |")
        print("    |   /     \\   |")
        print("     \\  \\_____/  /")
        print("      '._     _.'")
        print("         '---'")
    elif room == "vault":
        print("   __________________")
        print("  /                  \\")
        print(" |   [============]   |")
        print(" |   [   V A U L T ]  |")
        print(" |   [============]   |")
        print("  \\__________________/")
    elif room == "tower":
        print("        /\\")
        print("       /  \\")
        print("      /____\\")
        print("      |    |")
        print("      | [] |")
        print("      |____|")
        print("     /|    |\\")
        print("    /_|____|_\\")
    elif room == "roof":
        print("      /\\      /\\")
        print("     /  \\    /  \\")
        print("    /____\\  /____\\")
        print("   |      ||      |")
        print("   |______||______|")
        print("  ~~~~~~~~~~~~~~~~~~")
    elif room == "cellar":
        print("   ________________")
        print("  |  ____________  |")
        print("  | |            | |")
        print("  | |  CELLAR    | |")
        print("  | |____________| |")
        print("  |________________|")
    elif room == "boiler":
        print("     ___________")
        print("    |  _______  |")
        print("    | |  (O)  | |")
        print("    | |_______| |")
        print("    |___________|")
        print("     \\_________/")
    elif room == "kitchen":
        print("   ______________")
        print("  |  ___    ___  |")
        print("  | |   |  |   | |")
        print("  | |___|  |___| |")
        print("  |______________|")
    elif room == "tunnel":
        print("  ====================")
        print("  |  .  .  .  .  .   |")
        print("  |==================|")
        print("  |  .  .  .  .  .   |")
        print("  ====================")


# ---------------------------------------------------------------
# Room text
# ---------------------------------------------------------------

def describe(room):
    # Print the immersive description for one room.
    if room == "foyer":
        print("Moonlight falls through the tall doors in pale bars. Dust turns")
        print("slowly in the still air. Somewhere above you, a gear groans and")
        print("stops. The building feels awake.")
    elif room == "hall":
        print("Portraits line the hall, their faces lost in shadow. A narrow")
        print("cabinet stands against the wall. At the north end, the tower")
        print("door is dark with rust.")
    elif room == "library":
        print("Shelves climb to the ceiling and lean over the aisle like old")
        print("trees. A note waits on the desk under a dead lamp. A lantern")
        print("hangs by the door.")
    elif room == "garden":
        print("Cold grass soaks through your shoes. A dry fountain rings the")
        print("center of the yard. The vault door in the north wall is sealed")
        print("with a brass dial.")
    elif room == "observatory":
        print("The dome is open to the night. The telescope points at a sky")
        print("crowded with stars. The roof hatch above the ladder is bolted")
        print("shut.")
    elif room == "vault":
        print("The vault is smaller than its door suggests. Velvet lines a")
        print("single shelf. A pendulum rests there like a sleeping thing.")
    elif room == "tower":
        print("The clock mechanism fills the room, a forest of brass and iron.")
        print("Three empty sockets wait in the central wheel. The whole tower")
        print("is silent.")
    elif room == "roof":
        print("Wind hits your face. The town lights are far below. Behind you,")
        print("the clock face begins to turn.")
    elif room == "cellar":
        print("The stairs end in black air. Pipes sweat along the walls.")
        print("Something metal glints behind the lowest pipe.")
    elif room == "boiler":
        print("Heat presses in. The boiler ticks as it cools. A coin lies in")
        print("the ash beneath the grate.")
    elif room == "kitchen":
        print("Cold stoves and empty counters. A pot hangs above the island.")
        print("The back door is painted shut.")
    elif room == "tunnel":
        print("The tunnel is low and wet. Roots push through the brick. Water")
        print("moves somewhere in the dark.")


# ---------------------------------------------------------------
# Items
# ---------------------------------------------------------------

def item_location(item):
    # Return the room where an item starts.
    if item == "key":
        return "garden"
    elif item == "note" or item == "lantern":
        return "library"
    elif item == "cog":
        return "cellar"
    elif item == "spring":
        return "tunnel"
    elif item == "pendulum":
        return "vault"
    elif item == "oil":
        return "hall"
    elif item == "coin":
        return "boiler"
    elif item == "photo":
        return "foyer"
    elif item == "bread":
        return "kitchen"
    else:
        return "nowhere"


def find_item(words):
    # Return the first known item name found in the command words.
    for word in words:
        if word in item_names:
            return word
    return ""


def show_items(room):
    # Print the items that are still lying in this room.
    print()
    if room == "garden" and "key" not in inventory:
        print("A brass key lies in the grass.")
    if room == "foyer" and "photo" not in inventory:
        print("A framed photo lies face down on the floor.")
    if room == "library":
        if "note" not in inventory:
            print("A folded note waits on the desk.")
        if "lantern" not in inventory:
            print("A lantern hangs by the door.")
    if room == "cellar" and "cog" not in inventory:
        print("A brass cog is wedged behind a pipe.")
    if room == "tunnel" and "spring" not in inventory:
        print("A steel spring glints in the mud.")
    if room == "vault" and "pendulum" not in inventory:
        print("A pendulum rests on a velvet shelf.")
    if room == "hall" and cabinet_open and "oil" not in inventory:
        print("An oil can sits inside the open cabinet.")
    if room == "boiler" and "coin" not in inventory:
        print("A tarnished coin lies in the ash.")
    if room == "kitchen" and "bread" not in inventory:
        print("A loaf of bread sits on the counter.")


def read_note():
    # Print the text written on the note.
    print('The note reads: "The vault dial remembers 1847."')
    print('A second line says: "Wind the clock and the roof will open."')


# ---------------------------------------------------------------
# Navigation and display helpers
# ---------------------------------------------------------------

def show_exits(r, c):
    # Print the directions that are inside the map.
    exits = []
    if r > 0:
        exits.append("north")
    if r < 2:
        exits.append("south")
    if c < 3:
        exits.append("east")
    if c > 0:
        exits.append("west")
    print("Exits: " + ", ".join(exits))


def enter_room(room, r, c):
    # Show the room art, description, items, and exits.
    print()
    show_art(room)
    print()
    describe(room)
    show_items(room)
    show_exits(r, c)


def show_map():
    # Draw the building map from the grid.
    print()
    border = "+"
    for c in range(4):
        border = border + "------+"
    print(border)
    for r in range(3):
        line = "|"
        for c in range(4):
            name = grid[r][c]
            if name == location:
                label = ">" + name[:4].upper()
            elif name in visited:
                label = " " + name[:4].upper()
            else:
                label = " ????"
            while len(label) < 6:
                label = label + " "
            line = line + label + "|"
        print(line)
        print(border)
    print("> you are here. ???? is unexplored.")


def show_inventory(items):
    # Print the inventory list and the number of fitted clock parts.
    print()
    if len(items) == 0:
        print("You are carrying nothing.")
    else:
        print("You are carrying:")
        for item in items:
            print("- " + item)
    print("Clock parts fitted: " + str(len(installed)) + " of 3.")


def show_help():
    # Print the goal and the command list.
    print()
    print("THE CLOCKTOWER")
    print("The clock stopped at midnight, and every door sealed itself.")
    print("Restart the clock, then find a way to the roof.")
    print()
    print("COMMANDS")
    print("go <direction>   north, south, east, or west")
    print("take <item>      pick up an item")
    print("use <item>       use or read an item")
    print("inventory        list what you are carrying")
    print("map              draw the building map")
    print("look             describe this room again")
    print("help             show this list")
    print("quit             stop playing")


def next_room(r, c, direction):
    # Return the row and column that one step in a direction reaches.
    if direction == "north":
        return [r - 1, c]
    elif direction == "south":
        return [r + 1, c]
    elif direction == "east":
        return [r, c + 1]
    else:
        return [r, c - 1]


# ---------------------------------------------------------------
# Opening
# ---------------------------------------------------------------

show_help()
enter_room(location, row, col)


# ---------------------------------------------------------------
# Main game loop
# ---------------------------------------------------------------

while True:
    command = input("> ")
    command = command.lower().strip()
    words = command.split()

    # Empty input
    if len(words) == 0:
        print("Type a command. Type help if you are stuck.")

    # Quit
    elif words[0] == "quit":
        print("You let the clock stay stopped. The tower keeps its silence.")
        break

    # Help
    elif words[0] == "help":
        show_help()

    # Map
    elif words[0] == "map":
        show_map()

    # Look
    elif words[0] == "look":
        enter_room(location, row, col)

    # Inventory
    elif words[0] == "inventory":
        show_inventory(inventory)

    # Movement
    elif words[0] == "go":
        if len(words) < 2:
            print("Go where? north, south, east, or west.")
        elif words[1] not in ["north", "south", "east", "west"]:
            print("Use north, south, east, or west.")
        else:
            direction = words[1]
            place = next_room(row, col, direction)
            new_row = place[0]
            new_col = place[1]

            if new_row < 0 or new_row > 2 or new_col < 0 or new_col > 3:
                print("A wall blocks the way.")
            else:
                target = grid[new_row][new_col]

                if target == "cellar" and "lantern" not in inventory:
                    print("The stairs down are pitch black. You need a light.")

                elif target == "vault" and not vault_open:
                    try:
                        guess = int(input("The brass dial wants a four digit code: "))
                    except ValueError:
                        print("The dial clicks back. Numbers only.")
                        guess = -1
                    if guess == vault_code:
                        vault_open = True
                        row = new_row
                        col = new_col
                        location = target
                        if location not in visited:
                            visited.append(location)
                        print("The bolts slide back.")
                        enter_room(location, row, col)
                    else:
                        print("The vault door does not move.")

                elif target == "tower" and not tower_open:
                    print("The tower door is rusted shut. Oil might free it.")

                elif target == "roof" and not clock_fixed:
                    print("The roof hatch is bolted. The clock must run first.")

                else:
                    row = new_row
                    col = new_col
                    location = target

                    if location == "roof":
                        escaped = True
                        break

                    if location not in visited:
                        visited.append(location)

                    enter_room(location, row, col)

    # Taking items
    elif words[0] == "take":
        item = find_item(words)
        if item == "":
            print("Take what?")
        elif item in inventory:
            print("You already have that.")
        elif item_location(item) != location:
            print("There is no " + item + " here.")
        elif item == "oil" and not cabinet_open:
            print("The cabinet is closed. You need a key.")
        else:
            inventory.append(item)
            print("You take the " + item + ".")
            if item == "note":
                read_note()

    # Using items
    elif words[0] == "use":
        item = find_item(words)
        if item == "":
            print("Use what?")
        elif item not in inventory:
            print("You do not have that.")
        elif item == "note":
            read_note()
        elif item == "key":
            if location == "hall":
                if cabinet_open:
                    print("The cabinet is already open.")
                else:
                    cabinet_open = True
                    print("The key turns. The cabinet swings open.")
            else:
                print("There is no lock here for that key.")
        elif item == "oil":
            if location == "hall":
                if tower_open:
                    print("The tower door is already oiled.")
                else:
                    tower_open = True
                    inventory.remove("oil")
                    print("You work the oil into the hinge. The tower door can open now.")
            else:
                print("There is no rusted lock here.")
        elif item == "lantern":
            print("The lantern is already lit. Its light will get you down to the cellar.")
        elif item == "coin":
            print("The coin is old and warm. It will not open anything.")
        elif item == "photo":
            print("The photo shows the clockmaker. He is holding a brass key.")
        elif item == "bread":
            print("The bread is hard as a brick.")
        elif item in ["cog", "spring", "pendulum"]:
            if location != "tower":
                print("That part belongs in the clock mechanism.")
            else:
                inventory.remove(item)
                installed.append(item)
                print("You fit the " + item + " into the clock.")
                if len(installed) == 3:
                    clock_fixed = True
                    print("The clock shudders, then ticks. Somewhere above, a bolt slides open.")
        else:
            print("Nothing happens.")

    # Anything else
    else:
        print("Unknown command. Type help for the command list.")


# ---------------------------------------------------------------
# Ending
# ---------------------------------------------------------------

if escaped:
    print()
    show_art("roof")
    print()
    print("The clock strikes twelve behind you, then keeps going.")
    print("You climb onto the roof and into the cold night air.")
    print("You escaped the clocktower.")
