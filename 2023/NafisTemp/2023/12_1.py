import sys
sys.path.insert(0, '../')

import re


import aoc
import grid
import point

import functools


# PART 1
ans = 0


# input = aoc.readInputRaw('input12.txt')
lines = aoc.readInputLines('testinput12.txt')
lines = [l.rstrip() for l in lines]

def getArrangements(conditions, nums):
    #     # . # # # # # . # #
    if '?' not in conditions:
        hashGroups = [s for s in conditions.split(".") if len(s) > 0]
        if len(hashGroups) != len(nums):
            return 0
        for i in range(len(nums)):
            if nums[i] != len(hashGroups[i]):
                return 0
        return 1
    
    return getArrangements(conditions.replace('?', '.', 1), nums) + getArrangements(conditions.replace('?', '#', 1), nums)

for i in range(len(lines)):
    print("line", i)
    line = lines[i]
    conditions, nums = line.split()
    nums = [int(n) for n in nums.split(",")]

    # print("testing", line)
    a = getArrangements(conditions, nums)
    print("  got", a)

    ans += a


print(ans)