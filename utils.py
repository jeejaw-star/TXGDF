import sys
def error(error):
    print(f"TXGDF error at line {error.line}: {error.msg}")
    sys.exit(1)

class Error:
    def __init__(self,line,msg):
        self.line = line
        self.msg = msg
    def config(self,newline,newmsg):
        self.line=newline
        self.msg=newmsg