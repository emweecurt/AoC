import sys
sys.path.insert(0, '../')

import re


import aoc
import grid
import point

import functools


# PART 1: 9m 30s
ans = 0

def getExtrapValue(nums):
    lines = [nums]

    while lines[-1].count(0) != len(lines[-1]):
        lastLine = lines[-1]
        nextNums = [lastLine[i] - lastLine[i - 1] for i in range(1, len(lastLine))]
        lines.append(nextNums)
    
    ret = 0
    for line in lines:
        ret += line[-1]

    return ret



# input = aoc.readInputRaw('input9.txt')
lines = aoc.readInputLines('input9.txt')

for line in lines:
    nums = [int(x) for x in line.rstrip().split()]
    print(nums)
    ans += getExtrapValue(nums)

print(ans)