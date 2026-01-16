import sys
sys.path.insert(0, '../')

import re


import aoc
import grid
import point

import functools

def getReflectionRow(g, ignoreRow = -1):
    for y in range(grid.height(g) - 1):
        if y == ignoreRow:
            continue

        if isReflectionRow(g, y):
            return y
    
    return -1

def getReflectionCol(g, ignoreCol = -1):
    for x in range(grid.width(g) - 1):
        if x == ignoreCol:
            continue

        if isReflectionCol(g, x):
            return x
    
    return -1

def flip(g, x, y):
    currVal = grid.get(g, x, y)
    newVal = '.' if currVal == '#' else '#'
    grid.set(g, x, y, newVal)

def getSmudgedReflectionNumber(g):
    originalRow = getReflectionRow(g)
    originalCol = getReflectionCol(g) if originalRow == -1 else -1

    for y in range(grid.height(g)):
        for x in range(grid.width(g)):
            flip(g, x, y)
            newRow = getReflectionRow(g, ignoreRow = originalRow)
            newCol = getReflectionCol(g, ignoreCol=originalCol) if newRow == -1 else -1
            flip(g, x, y)

            if newRow != -1:
                return 100 * (newRow + 1)
            if newCol != -1:
                return newCol + 1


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

# PART 2
ans = 0


inputRaw = aoc.readInputRaw('input13.txt')

inputs = inputRaw.split('\n\n')

for input in inputs:
    g = grid.fromString(input)
    ans += getSmudgedReflectionNumber(g)


print(ans)