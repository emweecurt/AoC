import sys
sys.path.insert(0, '../')

import re


import aoc
import grid
import point

import functools

def tiltVerticalFully(g, colNum, isSouth):
    col = grid.getColumn(g, colNum)
    if isSouth:
        col = list(reversed(col))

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
    
    if isSouth:
        col =list(reversed(col))

    for y in range(len(col)):
        grid.set(g, colNum, y, col[y])



def tiltHorizontalFully(g, rowNum, isEast):
    row = g[rowNum]
    if isEast:
        row = list(reversed(row))

    def getNextFree(startIndex = 0):
        try:
            return row.index('.', startIndex)
        except ValueError:
            return len(row)

    nextFree = getNextFree()
    curr = nextFree + 1

    while curr < len(row):
        if row[curr] == '.':
            curr += 1
        elif row[curr] == 'O':
            # MOVE RIGHT
            row[nextFree] = 'O'
            row[curr] = '.'
            nextFree = getNextFree(nextFree + 1)
            curr + nextFree + 1
        elif row[curr] == '#':
            nextFree = getNextFree(curr)
            curr = nextFree + 1
    
    if isEast:
        row = list(reversed(row))

    for x in range(len(row)):
        grid.set(g, x, rowNum, row[x])

# PART 2
ans = 0


# inputRaw = aoc.readInputRaw('input14.txt')
lines = aoc.readInputLines('input14.txt')
lines = [l.rstrip() for l in lines]

g = grid.fromLines(lines)
d = {}
d[str(g)] = 0

for cycle in range(1, 92):
    # if cycle % 10000 == 0:
    print("on cycle", cycle)

    # prevGrid = grid.map(g, lambda x,y,c: c)

    for x in range(grid.width(g)):
        tiltVerticalFully(g, x, False)
    for y in range(grid.height(g)):
        tiltHorizontalFully(g, y, False)
    for x in range(grid.width(g)):
        tiltVerticalFully(g, x, True)
    for y in range(grid.height(g)):
        tiltHorizontalFully(g, y, True)
    
    gStr = str(g)
    if gStr in d:
        print("duplciate grid after cycle", cycle, "with value", d[gStr])
        # break
    else:
        d[gStr] = cycle

# for y in range(grid.height(g)):
#     print(''.join(g[y]))

for y in range(grid.height(g)):
    numRocks = len([c for c in g[y] if c == 'O'])
    mult = grid.height(g) - y
    ans += numRocks * mult

print(ans)