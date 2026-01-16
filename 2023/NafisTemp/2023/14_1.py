import sys
sys.path.insert(0, '../')

import re


import aoc
import grid
import point

import functools

def tiltNorthFully(g, colNum):
    col = grid.getColumn(g, colNum)

    def getNextFree(startIndex = 0):
        try:
            return col.index('.', startIndex)
        except ValueError:
            return len(col)

    nextFree = getNextFree()
    curr = nextFree + 1

    while curr < len(col):
        if col[curr] == '.':
            curr += 1
        elif col[curr] == 'O':
            # MOVE DOWN
            col[nextFree] = 'O'
            col[curr] = '.'
            nextFree = getNextFree(nextFree + 1)
            curr + nextFree + 1
        elif col[curr] == '#':
            nextFree = getNextFree(curr)
            curr = nextFree + 1
    
    for y in range(len(col)):
        grid.set(g, colNum, y, col[y])


# PART 1
ans = 0


# inputRaw = aoc.readInputRaw('input14.txt')
lines = aoc.readInputLines('input14.txt')
lines = [l.rstrip() for l in lines]

g = grid.fromLines(lines)

for x in range(grid.width(g)):
    tiltNorthFully(g, x)

for y in range(grid.height(g)):
    numRocks = len([c for c in g[y] if c == 'O'])
    mult = grid.height(g) - y
    ans += numRocks * mult

print(ans)