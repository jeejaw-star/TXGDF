class HeaderError(Exception):
    pass

class DataItemError(Exception):
    pass

def parse(TXGDF_code):
    data = TXGDF_code.splitlines()
    heading = None
    parsed = {}
    currdata = {}

    for line in data:
        line = line.strip()
        if not line:
            continue

        if line.startswith("["):
            if heading:
                parsed[heading] = currdata
                currdata = {}
            if line not in ["[rooms]", "[objects]", "[exits]", "[entities]"]:
                raise HeaderError(f"{line} not a valid header")
            heading = line
        elif line.startswith("$"):
            continue
        else:
            if heading is None:
                raise HeaderError("Must have a heading")
            
            p = line.split(":")
            try:
                if heading == "[rooms]":
                    currdata[p[0]] = {
                        "desc": p[1],
                        "exits": p[2].split(",") if p[2] else []
                    }
                elif heading == "[objects]":
                    currdata[p[0]] = {
                        "desc": p[1],
                        "loc": p[2],
                        "damage": p[3]
                    }
                elif heading == "[exits]":
                    currdata[p[0]] = {
                        "exit": p[1]
                    }
                elif heading == "[entities]":
                    currdata[p[0]] = {
                        "desc": p[1],
                        "damage": p[2],
                        "hp": p[3],
                        "AI": p[4],
                        "loc":p[5]
                    }
            except IndexError:
                raise DataItemError(f"Not enough arguments for item of type {heading}")

    if heading:
        parsed[heading] = currdata

    return parsed

