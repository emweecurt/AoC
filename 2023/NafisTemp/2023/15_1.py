import sys
sys.path.insert(0, '../')

import re


import aoc
import grid
import point

import functools


def getHash(s):
    ret = 0
    for c in s:
        ret += ord(c)
        ret *= 17
        ret = ret % 256
    
    return ret


# PART 1
ans = 0


# inputRaw = aoc.readInputRaw('input15.txt')
lines = aoc.readInputLines('input15.txt')
lines = [l.rstrip() for l in lines]

line = lines[0]
strs = line.split(',')

ans = sum([getHash(s) for s in strs])


print(ans)