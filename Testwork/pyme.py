import re as rex
import heapq
from collections import deque, Counter, UserDict
from itertools import permutations, zip_longest
from datetime import datetime

#py -3 -m venv <name> for environment creation
# python -u "C:\Users\JosephET\Documents\VS Code\Workspace\Testwork\pyme.py"
# & C:/Users/JosephET/Envs/MyVirEnv/Scripts/Activate.ps1



# controller = rex.compile(r"([a-z])\1")
# controller = rex.compile(r"(\d)\1")
# controller = rex.compile(r"(\d)\1\1")

# prior index are accted for (except the xter in-between) but idx of the last two digits is only provided (e.g "Passw652rd "gives indexes of ss + 52)
# controller = rex.compile(r"([a-z])\1.*(.)\d")  # first identical xter + any xter + first identical digit / xter 


# controller = rex.compile(r"([a-z])\1+([a-z])+(\d)") # first identical xter + any xter + first one digit 
controller = rex.compile(r"(\d){3}")

# testStr = "Passw94rd"
# testStr = "Passqzsxoh77rd"
# testStr = "Passohkkrd"
# testStr = "Passw6665rd"
testStr = "Passw652rd"




if controller.search(testStr):
    regs = controller.search(testStr).regs
    grp = controller.search(testStr).group()
    print(f"Yes | {grp} | {regs}")
else:
    print("No", controller.search(testStr))


# strr = "DressXOutfit"
# re = rex.compile(r"(?:.+)(?:(s)\1)(?P<name>\B\w).+").search(strr) # X
# print(re.groupdict())




words = ["acca", "bbbb", "caca"]
# words = ["acca", "b", "caca"] # infinit loop
target = "aba"

def formTarget(wor: list[str], tar: str) -> int:
    step = 0
    counter = 0
    j = 0
    res = []
    while True:
        if wor[j].find(tar[step]) != -1:
            counter += 1
            idx = wor[j].find(tar[step])
            wor[j] = wor[j].replace(wor[j][idx], '', 1)
        j = (j + 1) % len(wor)
        if counter == 0:
            break
        elif counter == len(tar):
            res.append(counter)
            counter = 0
        step = (step + 1) % len(tar)
    return sum(res)
targ = formTarget(words, target)
# print(targ)

ss = {
    'name': 'Tosin',
    'age': 10,
    'kin': ['Gemini', 'Princess-like']
}
# print(ss["kin"])
test_it = " tosin,joseph/emmanuel"
# splitter = rex.split(r"\W+", test_it.strip(' '))
splitter = rex.match(r"\W+", test_it.strip(' '))
# print(splitter)

'''
s = "readar"

def solve(s: str) -> list[str]:
    counter = Counter(s)
    print('Regular Count:', counter) # Counter({'r': 2, 'a': 2, 'e': 1, 'd': 1})
    print('Regular Count in dict:', dict(counter)) # {'r': 2, 'e': 1, 'a': 2, 'd': 1}
    print('Count Elements in list:', list(counter.elements())) # ['r', 'r', 'e', 'a', 'a', 'd']
    print('Count items:', counter.items()) # dict_items([('r', 2), ('e', 1), ('a', 2), ('d', 1)])
    print('Count Keys:', counter.keys()) # dict_keys(['r', 'e', 'a', 'd'])
    print('Count, values:', counter.values()) # dict_values([2, 1, 2, 1])
solve(s)
'''

# strr = "DressXOutfit"
# re = rex.compile(r".+(?:(s)\1)(?P<name>\w).+").search(strr) # X
# print(re.groups())

from typing import TypedDict, NotRequired, Optional
class Table(TypedDict):
    id: int
    name: str
    parent_id: int | None
    children: NotRequired[list] = []

class UserTable(UserDict):
    def __setitem__(self, key, item):
        # Turns key to uppercase
        # if isinstance(key, str):
        #     key = key.upper()
        return super().__setitem__(key, item)
        
user: UserTable = UserTable(username='Tosin', age=10)
# user['username'] = 'Tosin'
# user['age'] = 10

print("User Dict:", user)


prob = [
    {"id": 1, "name": "Electronics", "parent_id": None},
    {"id": 2, "name": "Laptops", "parent_id": 1},
    {"id": 3, "name": "Smartphones", "parent_id": 1},
    {"id": 4, "name": "Ultrabooks", "parent_id": 2},
    {"id": 5, "name": "Gaming Laptops", "parent_id": 2},
    {"id": 6, "name": "Accessories", "parent_id": None},
]

# prob = [
#     {"id": 1, "name": "Electronics", "parent_id": None},
#     {"id": 2, "name": "Laptops", "parent_id": 1},
#     {"id": 3, "name": "Smartphones", "parent_id": 2},
#     {"id": 4, "name": "Ultrabooks", "parent_id": 3},
#     {"id": 5, "name": "Gaming Laptops", "parent_id": 4},
#     {"id": 6, "name": "Accessories", "parent_id": None},
# ]



def table(arr: list[Table]) -> list[Table]:

    res: list[Table] = []

    def recursion(id: int) -> list[Table]:
        sub: list[Table] = []
        for row in arr:
            child: Table = {}
            if id == row['parent_id']:
                child = row
                grandChildren = recursion(child['id'])
                child["children"] = grandChildren if len(grandChildren) > 0 else []
                sub.append(child)
        return sub

    for row in arr:
        if row['parent_id'] == None:
            children = recursion(row['id'])
            row['children'] = children
            res.append(row)

        # if row == arr[-1]:
        #     st = [x for x in res if x['parent_id'] == None]
        #     res = st
    return res
w = table(prob)
# print(w)

amount = 3

def spiral(s: int) -> list[int]:
    m = (s * s) + 1
    matrix = [[0] * s for _ in range(s)]
    # Right, Down, left, Up
    direction = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    dir = 0
    row, col = 0, 0

    for i in range(1, m):
        matrix[row][col] = i
        nw_row, nw_col = row + direction[dir][0], col + direction[dir][1]

        if 0 <= nw_row < s and 0 <= nw_col < s and matrix[nw_row][nw_col] == 0:
            row, col = nw_row, nw_col
        else:
            dir = (dir + 1) % len(direction)
            row, col = row + direction[dir][0], col + direction[dir][1]
    return matrix
print(*spiral(amount), sep='\n')


        

    

































































                    




















       



    

   





























































print(end=None)
for_date = datetime.now()
# print(for_date.strftime("| %H:%M %b %m %a %d |"))
print(for_date.strftime("| %c |"))

# for_map = map(lambda x, y: x * y, [1, 2, 7, 5], [0, 2, 2, 5])
# print(set(for_map)) # Heap-like storage
# print(list(for_map))



'''
n = [7, 2, 8, 1, 9, 0, 5]
# Both in ascending order

temp: int
jay: int
for i in range(1, len(n)):
    temp = n[i]
    jay = i - 1
    while temp < n[jay] and (jay >= 0):
        n[jay + 1] = n[jay]
        jay = jay - 1
    n[jay + 1] = temp

print(n)
'''

'''
n = [7, 2, 8, 1, 9, 0, 5]
tempo: int
for i in range(len(n)):
    for j in range(i + 1, len(n)):
        if n[i] > n[j]:
            tempo = n[i]
            n[i] = n[j]
            n[j] = tempo

print(n)
'''
    
