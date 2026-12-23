from pprint import pprint
import sys, signal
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
cat:this is a cat:x:x:x:start"""
import compilers.TXGDF_Dict
__TXGDF_CODE__=compilers.TXGDF_Dict.parse(__TXGDF_CODE__)
program = __TXGDF_CODE__

player_health=100
player_room=program["[rooms]"]["start"]
while True:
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
    elif cmd == "inventory":
         inventory = []
         for objec in program["[objects]"]:
              if program["[objects]"][objec]["loc"] == "inventory":
                inventory.append(program["[objects]"][objec])
         print(inventory)
    elif moved:
        pass
    elif cmd == "quit":
        sys.exit()
    elif cmd == "debug":
        pprint(program)
    else:
        print("Invalid command\n")

    