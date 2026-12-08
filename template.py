from pprint import pprint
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
cat:x:x:x:x:start"""
import compilers.TXGDF_Dict
__TXGDF_CODE__=compilers.TXGDF_Dict.parse(__TXGDF_CODE__)

program = __TXGDF_CODE__
pprint(program)
player_health=100
player_inventory=[]
player_room=program["[rooms]"]["start"]
while True:
    print("{}".format(player_room["desc"]))
    for objec in program["[objects]"]:
            if program["[rooms]"][program["[objects]"][objec]["loc"]]==player_room:
                print("{} is here.".format(objec))
    for entity in program["[entities]"]:
        if program["[rooms]"][program["[entities]"][entity]["loc"]]==player_room:
            print(f"{entity} is here.")
    for exit in player_room["exits"]:
         print(f"You can go {exit}")
    cmd=input(">>>")
    for e in player_room["exits"]:
        if cmd == e:
            player_room_name = program["[exits]"][e]["exit"]
            player_room=program["[rooms]"][player_room_name]