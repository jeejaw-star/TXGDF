program = __TXGDF_CODE__

player_health=100
player_inventory=[]
player_room=program["[rooms]"][1]
while True:
    print(f"{player_room["desc"]}")
    for objec in program["[objects]"]:
        if objec["loc"]==player_room.keys()[0]:
            print(f"{objec.keys()[0]} is here.")
    for entity in program["[entities]"]:
        if entity["loc"]==player_room.keys()[0]:
            print(f"{entity.keys()[0]} is here.")
    cmd=input(">>>")
    