import sys
sys.path.insert(0, '../')

import re


import aoc
import grid
import point

import functools

dirs = ['up', 'right', 'down', 'left']
dirFuncs = {
    'up': point.up,
    'right': point.right,
    'down': point.down,
    'left': point.left
}

def cw(dir):
    return dirs[(dirs.index(dir) + 1) % 4]

def ccw(dir):
    return dirs[(dirs.index(dir) + 3) % 4]

def nextPos(pos, dir):
    return dirFuncs[dir](pos)

def nextStep(g, pos, dir):
    val = grid.get(g, pos[0], pos[1])
    if val == '.':
        return (nextPos(pos, dir), dir)
    if val == '|' and (dir == 'up' or dir == 'down'):
        return (nextPos(pos, dir), dir)
    if val == '-' and (dir == 'left' or dir == 'right'):
        return (nextPos(pos, dir), dir)
    
    if val == '/':
        if dir == 'up' or dir == 'down':
            newDir = cw(dir)
        else:
            newDir = ccw(dir)
        return (nextPos(pos, newDir), newDir)
    
    if val == '\\':
        if dir == 'up' or dir == 'down':
            newDir = ccw(dir)
        else:
            newDir = cw(dir)
        return (nextPos(pos, newDir), newDir)
    
    print("nextStep() doesn't know what to do!")
    return -1

# PART 1

# inputRaw = aoc.readInputRaw('input16.txt')
lines = aoc.readInputLines('input16.txt')
lines = [l.rstrip() for l in lines]

g = grid.fromLines(lines)

startingPositions = []
startingPositions += [((x, 0), 'down') for x in range(grid.width(g))]
startingPositions += [((x, grid.height(g) - 1), 'up') for x in range(grid.width(g))]
startingPositions += [((0, y), 'right') for y in range(grid.height(g))]
startingPositions += [((grid.width(g) - 1, y), 'left') for y in range(grid.height(g))]

print(startingPositions)

def getEnergyLevel(startingPosition):
    ans = 0

    energized = grid.map(g, lambda x,y,c: False)

    beams = [startingPosition]
    beamCache = set()
    beamCache.add(beams[0])

    run = 0
    while len(beams) > 0:
        run += 1
        for beamIndex in range(len(beams)):
            beam = beams[beamIndex]
            beamPos, beamDir = beam

            grid.set(energized, beamPos[0], beamPos[1], True)

            val = grid.get(g, beamPos[0], beamPos[1])
            # print(val)

            if val == '|' and (beamDir == 'left' or beamDir == 'right'):
                beams[beamIndex] = (point.up(beamPos), 'up')
                beams.append((point.down(beamPos), 'down'))
            elif val == '-' and (beamDir == 'up' or beamDir == 'down'):
                beams[beamIndex] = (point.right(beamPos), 'right')
                beams.append((point.left(beamPos), 'left'))
            else:
                beams[beamIndex] = nextStep(g, beamPos, beamDir)
        
        # remove beams that are out of the grid
        # print(beams)
        beams = [b for b in beams if grid.has(g, b[0][0], b[0][1])]

        # remove beams that are in the cache
        beams = [b for b in beams if b not in beamCache]

        # add beams to cache
        for beam in beams:
            beamCache.add(beam)

    for x in range(grid.width(energized)):
        for y in range(grid.height(energized)):
            if grid.get(energized, x, y):
                ans += 1
    
    return ans

print(max([getEnergyLevel(p) for p in startingPositions]))
