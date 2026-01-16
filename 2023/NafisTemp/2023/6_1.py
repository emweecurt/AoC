import sys
sys.path.insert(0, '../')

import re


import aoc
import grid
import point

# PART 1: 8min 20 sec

def ways(time, dist, distSoFar, speedSoFar):
    if time == 0:
        if distSoFar > dist:
            return 1
        return 0
    
    return ways(time - 1, dist, distSoFar, speedSoFar + 1) + ways(0, dist, distSoFar + time * speedSoFar, speedSoFar)

# puzzleInput = aoc.readInputRaw('input6.txt')
lines = aoc.readInputLines('input6.txt')

ans = 1

# times = [7, 15, 30]
# dists = [9, 40, 200]

times = [48,     93,     84,     66]
dists = [261   ,1192   ,1019   ,1063]

for i in range(0, len(times)):
    time = times[i]
    dist = dists[i]

    ans *= ways(time, dist, 0, 0)

print(ans)
