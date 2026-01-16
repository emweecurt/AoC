import sys
sys.path.insert(0, '../')

import re


import aoc
import grid
import point

import functools


def getReflectionNumber(g):
    for y in range(grid.height(g) - 1):
        if isReflectionRow(g, y):
            return 100 * (y+1)
        
    for x in range(grid.width(g) - 1):
        if isReflectionCol(g, x):
            return x+1

    return -1

def isReflectionRow(g, y):
    top = y
    bottom = y + 1

    while top >= 0 and bottom < grid.height(g):
        if g[top] != g[bottom]:
            return False
        top -= 1
        bottom += 1

    return True

def isReflectionCol(g, x):
    left = x
    right = x + 1

    while left >= 0 and right < grid.width(g):
        if grid.getColumn(g, left) != grid.getColumn(g, right):
            return False
        left -= 1
        right += 1

    return True

# PART 1
ans = 0


inputRaw = aoc.readInputRaw('input13.txt')
# lines = aoc.readInputLines('testinput13.txt')
# lines = [l.rstrip() for l in lines]

inputs = inputRaw.split('\n\n')

for input in inputs:
    g = grid.fromString(input)
    ans += getReflectionNumber(g)


print(ans)