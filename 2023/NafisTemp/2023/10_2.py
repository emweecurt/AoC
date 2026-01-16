import sys
sys.path.insert(0, '../')

import re


import aoc
import grid
import point

import functools


# PART 1
ans = 0

def getNextState(g, currState):
    currRow1, currCol1, dir = currState
    curr = grid.get(g, currCol1, currRow1)
    if curr == "|":
        if dir == "D":
            currRow1 += 1
        else:
            currRow1 -= 1
    if curr == "-":
        if dir == "R":
            currCol1 += 1
        else:
            currCol1 -= 1
    if curr == "L":
        if dir == "D":
            currCol1 += 1
            dir = "R"
        else:
            currRow1 -= 1
            dir = "U"
    if curr == "J":
        if dir == "D":
            currCol1 -= 1
            dir = "L"
        else:
            currRow1 -= 1
            dir = "U"
    if curr == "7":
        if dir == "U":
            currCol1 -= 1
            dir = "L"
        else:
            currRow1 += 1
            dir = "D"
    if curr == "F":
        if dir == "U":
            currCol1 += 1
            dir = "R"
        else:
            currRow1 += 1
            dir = "D"
    
    return (currRow1, currCol1, dir)

# input = aoc.readInputRaw('input10.txt')
lines = aoc.readInputLines('input10.txt')
lines = [l.rstrip() for l in lines]

g = grid.fromLines(lines)

startRow = -1
startCol = -1
for row in range(grid.height(g)):
    for col in range(grid.width(g)):
        if grid.get(g, col, row) == 'S':
            startRow = row
            startCol = col

gSeen = grid.fromFill(grid.width(g), grid.height(g), False)
grid.set(gSeen, startCol, startRow, True)

# HARDCODED
state1 = (startRow, startCol + 1, "R")
grid.set(gSeen, startCol + 1, startRow, True)
# currRow1 = startRow
# currCol1 = startCol + 1
# dir = "R"
# state2 = (startRow + 1, startCol, "D")
# stepsFromStart = 1

while True:
    nextState1 = getNextState(g, state1)
    # nextState2 = getNextState(g, state2)

    if grid.get(gSeen, nextState1[1], nextState1[0]) == True:
        # overlapping now
        # ans = stepsFromStart
        break

    # if grid.get(gSeen, nextState2[1], nextState2[0]) == True:
    #     # overlapping now
    #     ans = stepsFromStart
    #     break

    grid.set(gSeen, nextState1[1], nextState1[0], True)
    # grid.set(gSeen, nextState2[1], nextState2[0], True)

    state1 = nextState1
    # state2 = nextState2
    # stepsFromStart += 1

# print(gSeen)

# print(ans)

def gridSetSafe(g, x, y, value):
    if grid.has(g, x, y):
        currVal = grid.get(g, x, y)
        if currVal != True:
            grid.set(g, x, y, value)

state1 = (startRow, startCol + 1, "R")

while True:
    currRow, currCol, currDir = state1
    # print(state1)

    if currDir == "U":
        gridSetSafe(gSeen, currCol - 1, currRow, "LEFT")
        gridSetSafe(gSeen, currCol + 1, currRow, "RIGHT")
    elif currDir == "D":
        gridSetSafe(gSeen, currCol + 1, currRow, "LEFT")
        gridSetSafe(gSeen, currCol - 1, currRow, "RIGHT")
    elif currDir == "L":
        gridSetSafe(gSeen, currCol, currRow + 1, "LEFT")
        gridSetSafe(gSeen, currCol, currRow - 1, "RIGHT")
    elif currDir == "R":
        gridSetSafe(gSeen, currCol, currRow - 1, "LEFT")
        gridSetSafe(gSeen, currCol, currRow + 1, "RIGHT")

    state1 = getNextState(g, state1)
    
    if state1[0] == startRow and state1[1] == startCol:
        # got back to S
        break

    nextRow, nextCol, nextDir = state1

    if currDir != nextDir:
        if nextDir == "U":
            gridSetSafe(gSeen, currCol - 1, currRow, "LEFT")
            gridSetSafe(gSeen, currCol + 1, currRow, "RIGHT")
        elif nextDir == "D":
            gridSetSafe(gSeen, currCol + 1, currRow, "LEFT")
            gridSetSafe(gSeen, currCol - 1, currRow, "RIGHT")
        elif nextDir == "L":
            gridSetSafe(gSeen, currCol, currRow + 1, "LEFT")
            gridSetSafe(gSeen, currCol, currRow - 1, "RIGHT")
        elif nextDir == "R":
            gridSetSafe(gSeen, currCol, currRow - 1, "LEFT")
            gridSetSafe(gSeen, currCol, currRow + 1, "RIGHT")


for r in gSeen:
    print(r)

def flood(g, startRow, startCol):
    checked = grid.fromFill(grid.width(g), grid.height(g), False)
    # grid.set(checked, col, row, True)

    valToFill = grid.get(g, startCol, startRow)
    # print("will flood with value", valToFill)

    q = [(startRow, startCol)]

    while len(q) > 0:
        row, col = q.pop()
        if row == 58 and col == 67:
            print("flood looking at", row, col)
        if grid.get(checked, col, row) == True:
            continue

        if grid.get(g, col, row) == False:
            print("setting", col, row, "to", valToFill)
            grid.set(g, col, row, valToFill)
        
        if grid.get(g, col, row) == valToFill:
            # add neighbors to queue
            for nx, ny in grid.neighbors4(g, col, row):
                q.append((ny, nx))

        grid.set(checked, col, row, True)

insideValue = "LEFT"
pointsToFlood = []
for row in range(0, grid.height(gSeen)):
    for col in range(0, grid.width(gSeen)):
        if grid.get(gSeen, col, row) == insideValue:
            pointsToFlood.append((row, col))

print(pointsToFlood)

for pointToFlood in pointsToFlood:
    flood(gSeen, pointToFlood[0], pointToFlood[1])

for r in gSeen:
    print(r)

insideCount = 0
for row in range(0, grid.height(gSeen)):
    for col in range(0, grid.width(gSeen)):
        if grid.get(gSeen, col, row) == insideValue:
            insideCount += 1

print("0, 0 value is", grid.get(gSeen, 0, 0))
print("inside count", insideCount)

# 890 too high