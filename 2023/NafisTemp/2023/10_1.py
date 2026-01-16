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

# HARDCODED
state1 = (startRow, startCol + 1, "R")
# currRow1 = startRow
# currCol1 = startCol + 1
# dir = "R"
state2 = (startRow + 1, startCol, "D")
stepsFromStart = 1

while True:
    nextState1 = getNextState(g, state1)
    nextState2 = getNextState(g, state2)

    if grid.get(gSeen, nextState1[1], nextState1[0]) == True:
        # overlapping now
        ans = stepsFromStart
        break

    if grid.get(gSeen, nextState2[1], nextState2[0]) == True:
        # overlapping now
        ans = stepsFromStart
        break

    grid.set(gSeen, nextState1[1], nextState1[0], True)
    grid.set(gSeen, nextState2[1], nextState2[0], True)

    state1 = nextState1
    state2 = nextState2
    stepsFromStart += 1

print(ans)