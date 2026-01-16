import sys
sys.path.insert(0, '../')

import re


import aoc
import grid
import point

# PART 2: 15 min 30 sec

def ways(time, dist):
    ans = 0

    currSpeed = 0

    for t in range(time, -1, -1):
        # let go now
        if t * currSpeed > dist:
            ans += 1
        
        currSpeed += 1

    return ans

ans = 1

time = 48938466
dist = 261119210191063

ans = ways(time, dist)

print(ans)
