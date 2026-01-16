import sys
sys.path.insert(0, '../')

import re


import aoc
import grid
import point

import functools


# PART 1
ans = 0

# input = aoc.readInputRaw('input11.txt')
lines = aoc.readInputLines('input11.txt')
lines = [l.rstrip() for l in lines]


g = grid.fromLines(lines)

# find empty rows
emptyRows = []
for r in range(grid.height(g)):
    isEmpty = True
    for c in range(grid.width(g)):
        if grid.get(g, c, r) != ".":
            isEmpty = False
            break
    
    if isEmpty:
        emptyRows.append(r)

# find empty columns
emptyCols = []
for c in range(grid.width(g)):
    isEmpty = True
    for r in range(grid.height(g)):
        if grid.get(g, c, r) != ".":
            isEmpty = False
            break
    
    if isEmpty:
        emptyCols.append(c)

# duplicate the empty rows
for emptyRow in reversed(emptyRows):
    g.insert(emptyRow, ['.' for i in range(grid.width(g))])

# duplicate the empty columns
for emptyCol in reversed(emptyCols):
    for r in range(grid.height(g)):
        g[r].insert(emptyCol, '.')

# find all galaxy locations
galaxyLocs = grid.find(g, "#")

# find manhattan distance between all pairs of galaxies
for g1 in range(0, len(galaxyLocs)):
    for g2 in range(g1 + 1, len(galaxyLocs)):
        ans += point.mDist(galaxyLocs[g1], galaxyLocs[g2])

print(ans)