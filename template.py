from pprint import pprint
import sys, signal
import json
from collections import deque

def next_room_toward(start, target):
    queue = deque([(start, None)])
    visited = {start}

    while queue:
        room_name, first_step = queue.popleft()
        if room_name == target:
            return first_step

        for exit_name in program["[rooms]"][room_name]["exits"]:
            destination = program["[exits]"][exit_name]["exit"]
            if destination not in visited:
                visited.add(destination)
                step = destination if first_step is None else first_step
                queue.append((destination, step))

    return None
SAVE_FILE = "txgdf_save.json"

def current_room_name():
    return next(
        name for name, room in program["[rooms]"].items()
        if room is player_room
    )

def save_game():
    state = {
        "player_health": player_health,
        "player_room": current_room_name(),
        "objects": program["[objects]"],
        "entities": program["[entities]"],
    }
    with open(SAVE_FILE, "w") as save_file:
        json.dump(state, save_file)

def restore_game():
    global player_health, player_room

    with open(SAVE_FILE) as save_file:
        state = json.load(save_file)

    player_health = state["player_health"]
    program["[objects]"] = state["objects"]
    program["[entities]"] = state["entities"]
    player_room = program["[rooms]"][state["player_room"]]
signal.signal(signal.SIGINT, signal.SIG_IGN)
__TXGDF_CODE__ = """
$this is a test program
[rooms]
start:This is the start:exit1
room:This is a room:exit2
[exits]
exit1:room
exit2:start
[objects]
block:This is a block:room:0
[entities]
cat:this is a cat:5:0:wander:start"""
import compilers.TXGDF_Dict
__TXGDF_CODE__=compilers.TXGDF_Dict.parse(__TXGDF_CODE__)
program = __TXGDF_CODE__

player_health=100
player_room=program["[rooms]"]["start"]
save_game()
while True:
    turn_used=True
    print("{}\n".format(player_room["desc"]))
    for objec in program["[objects]"]:
            if program["[rooms]"][program["[objects]"][objec]["loc"]]==player_room:
                print("{} is here.\n".format(objec))
    for entity in program["[entities]"]:
        if program["[rooms]"][program["[entities]"][entity]["loc"]]==player_room:
            print(f"{entity} is here.\n")
    for exit in player_room["exits"]:
         print(f"You can go {exit}")
    try:
        cmd = input(">>>")
    except EOFError:
        print("\nExiting.")
        break
    moved = False
    for e in player_room["exits"]:
        
        if cmd == e:
            player_room_name = program["[exits]"][e]["exit"]
            player_room=program["[rooms]"][player_room_name]
            moved=True
    
    if cmd == "get" or cmd.startswith("get "):
        parts = cmd.split(maxsplit=1)
        if len(parts) < 2:
            print("Usage: get <item>")
        else:
            item = parts[1]
            obj = program["[objects]"].get(item)
            room_name = next(
                (
                    name
                    for name, room in program["[rooms]"].items()
                    if room is player_room
                ),
                None,
            )

            if obj is None:
                print(f"There is no item named {item}.")
            elif room_name is None:
                print("Can't determine the current room.")
            elif obj["loc"] != room_name:
                print(f"{item} isn't here.")
            else:
                obj["loc"] = "inventory"
                print(f"You picked up {item}.")
    elif cmd == "drop" or cmd.startswith("drop "):
        parts = cmd.split(maxsplit=1)
        if len(parts) < 2:
            print("Usage: drop <item>")
        else:
            item = parts[1]
            obj = program["[objects]"].get(item)

            if obj is None or obj["loc"] != "inventory":
                print(f"{item} is not in your inventory")
            else:
                room_name = next(
                    (name for name, room in program["[rooms]"].items()
                    if room is player_room),
                    None,
                )
                if room_name is None:
                    print("Can't determine the current room")
                else:
                    obj["loc"] = room_name
    elif cmd.startswith("look ") or cmd == "look":
        parts = cmd.split(maxsplit=1)
        if len(parts) == 1:
            print("Usage: look <item>")
        else:
            thing = parts[1]
            matches = [
                program[section][thing]
                for section in ("[objects]", "[entities]")
                if thing in program[section]
            ]

            if not matches:
                print(f"There is no object or entity named {thing}.")
            elif len(matches) > 1:
                print(f"{thing} is ambiguous: an object and an entity share that name.")
            else:
                target = matches[0]
                room = program["[rooms]"].get(target["loc"])

                if room is not player_room:
                    print(f"You don't see {thing} here.")
                else:
                    print(target["desc"])
        turn_used=False
    elif cmd == "inventory":
         inventory = []
         for objec in program["[objects]"]:
              if program["[objects]"][objec]["loc"] == "inventory":
                inventory.append(program["[objects]"][objec])
         print(inventory)
         turn_used=False
    elif moved:
        pass
    elif cmd == "quit":
        sys.exit()
    elif cmd == "debug":
        pprint(program)
    elif cmd == "save":
        save_game()
        turn_used=False
    elif cmd == "health":
        print(f"Your health is {player_health}.")
    elif cmd == "load":
        restore_game()
    else:
        print("Invalid command\n")
        turn_used=False
    if turn_used:
        #Activate entities
        import random

        for entity_name, entity in list(program["[entities]"].items()):
            if entity["hp"] <= 0:
                del program["[entities]"][entity_name]
                continue

            if entity["AI"] == "wander":
                exits = program["[rooms]"][entity["loc"]]["exits"]
                if exits and random.randint(1, 10) == 1:
                    if program["[rooms]"][entity["loc"]] is player_room:
                        print(f"{entity_name} leaves the room.")

                    exit_name = random.choice(exits)
                    entity["loc"] = program["[exits]"][exit_name]["exit"]

                    if program["[rooms]"][entity["loc"]] is player_room:
                        print(f"{entity_name} enters the room.")
            player_room_name = current_room_name()

            if entity["AI"] == "cwander":
                if entity["loc"] == player_room_name:
                    entity["AI"] = "follow"
                else:
                    exits = program["[rooms]"][entity["loc"]]["exits"]
                    if exits and random.randint(1, 10) == 1:
                        exit_name = random.choice(exits)
                        entity["loc"] = program["[exits]"][exit_name]["exit"]
                        if entity["loc"] == player_room_name:
                            entity["AI"] = "follow"

            elif entity["AI"] == "follow":
                next_room = next_room_toward(entity["loc"], player_room_name)
                if next_room is not None:
                    entity["loc"] = next_room
            if entity["damage"] > 0 and program["[rooms]"][entity["loc"]]==player_room and entity["AI"]!="passive":
                player_health-=entity["damage"]
                print("{} does {} damage to you!".format(entity_name, entity["damage"]))

        if player_health <= 0:
            print("Game Over. Continue or quit?")
            try:
                decision = input().strip().lower()
            except EOFError:
                sys.exit()

            if decision == "continue":
                restore_game()
            else:
                sys.exit()
        