import sys
def error(error):
    print(f"TXGDF error at line {error.line}: {error.msg}")
    sys.exit()

class Error:
    def __init__(self,line,msg):
        self.line = line
        self.msg = msg