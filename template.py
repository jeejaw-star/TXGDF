from pprint import pprint
import sys
__TXGDF_CODE__ = """
$this is a test program
[rooms]
inventory:this is the inventory:None
start:This is the start:exit1
room:This is a room:exit2
[exits]
exit1:room
exit2:start
[objects]
block:This is a block:room:0
[entities]
cat:x:x:x:x:start"""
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
    cmd=input(">>>")
    moved = False
    for e in player_room["exits"]:
        
        if cmd == e:
            player_room_name = program["[exits]"][e]["exit"]
            player_room=program["[rooms]"][player_room_name]
            moved=True
    
    if cmd.startswith("get"):
        item_valid=False
        item = cmd.split(" ")[1]
        for objec in program["[objects]"]:
             objec_name=next(iter(program["[objects]"][objec].keys()))
             if item == objec and program["[rooms]"][program["[objects]"][objec]["loc"]]==player_room:
                  program["[objects]"][objec]["loc"]="inventory"
                  item_valid=True
        if not item_valid:
            print(f"{item} not a valid item")
    if cmd == "drop" or cmd.startswith("drop "):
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

    