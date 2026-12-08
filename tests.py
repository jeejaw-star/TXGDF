import compilers.TXGDF_Dict as TXGDF_Dict
from pprint import pprint
assert TXGDF_Dict.parse("[rooms]\ni:love:cats,dogs\nu:love:dad,mom") == {'[rooms]': {'i': {'desc': 'love', 'exits': ['cats', 'dogs']}, 'u': {'desc': 'love', 'exits': ['dad', 'mom']}}}
test_code = """[rooms]
room1:this is a room:exit1,exit2
[objects]
item:this is an item:room1:5
[exits]
exit1:room1
[entities]
cat:this is a cat:0:50:follow
$this is a comment"""
pprint(TXGDF_Dict.parse(test_code))