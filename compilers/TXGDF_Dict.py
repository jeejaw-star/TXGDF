import utils
generalError = utils.Error(None, None)
def parse(TXGDF_code):

    data = TXGDF_code.splitlines()

    heading = None
    parsed = {}
    currdata = {}
    ln=0
    for line in data:
        ln+=1
        line = line.strip()
        if not line:
            continue

        if line.startswith("["):
            if heading:
                parsed[heading] = currdata
                currdata = {}
            if line not in ["[rooms]", "[objects]", "[exits]", "[entities]"]:
                generalError.config(ln, f"{line} not a valid header")
                utils.error(generalError)
            heading = line
        elif line.startswith("$"):
            continue
        else:
            if heading is None:
                generalError.config(ln, "Must have a header")
                utils.error(generalError)
            
            p = line.split(":")
            try:
                if heading == "[rooms]":
                    if p[0] == 'inventory':
                        generalError.config(ln, "'inventory' room name reserved")
                        utils.error(generalError)
                    elif p[0] == "get":
                        generalError.config(ln, "'get' name reserved")
                        utils.error(generalError)
                    elif p[0] == "quit":
                        generalError.config(ln, "'quit' name reserved")
                        utils.error(generalError)
                    elif p[0] == "drop":
                        generalError.config(ln, "'drop' name reserved")
                        utils.error(generalError)
                    elif p[0] == "debug":
                        generalError.config(ln, "'debug' name reserved")
                        utils.error(generalError)
                    elif p[0] == "look":
                        generalError.config(ln, "'look' name reserved")
                        utils.error(generalError)
                    currdata[p[0]] = {
                        "desc": p[1],
                        "exits": p[2].split(",") if p[2] else []
                    }
                elif heading == "[objects]":
                    currdata[p[0]] = {
                        "desc": p[1],
                        "loc": p[2],
                        "damage": int(p[3])
                    }
                elif heading == "[exits]":
                    if p[0] == 'inventory':
                        generalError.config(ln, "'inventory' room name reserved")
                        utils.error(generalError)
                    elif p[0] == "get":
                        generalError.config(ln, "'get' name reserved")
                        utils.error(generalError)
                    elif p[0] == "quit":
                        generalError.config(ln, "'quit' name reserved")
                        utils.error(generalError)
                    elif p[0] == "drop":
                        generalError.config(ln, "'drop' name reserved")
                        utils.error(generalError)
                    elif p[0] == "debug":
                        generalError.config(ln, "'debug' name reserved")
                        utils.error(generalError)
                    elif p[0] == "look":
                        generalError.config(ln, "'look' name reserved")
                        utils.error(generalError)
                    currdata[p[0]] = {
                        "exit": p[1]
                    }
                elif heading == "[entities]":
                    currdata[p[0]] = {
                        "desc": p[1],
                        "damage": int(p[2]),
                        "hp": int(p[3]),
                        "AI": p[4],
                        "loc":p[5]
                    }
            except IndexError:
                generalError.config(ln, f"Not enough arguments for item of type {heading}")
                utils.error(generalError)
        
    if heading:
        parsed[heading] = currdata
    parsed["[rooms]"] = {
        "inventory": {"desc": "Inventory", "exits": []},
        **parsed.get("[rooms]", {}),
    }
    return parsed

