import sys
sys.path.insert(0, '../')

import re


import aoc
import grid
import point

import functools


# PART 1
ans = 0

# input = aoc.readInputRaw('input8.txt')
lines = aoc.readInputLines('input8.txt')


steps = list(lines[0].rstrip())
print(steps)

lines = lines[2:]

map = {}

for line in lines:
    res = re.match(r"(.*) = \((.*), (.*)\)", line)
    groups = res.groups()
    map[groups[0]] = (groups[1], groups[2])


times = 0
curr = 'AAA'

while curr != 'ZZZ':
    print("looping")
    for step in steps:
        if step == 'L':
            curr = map[curr][0]
        else:
            curr = map[curr][1]
    times += 1

ans = times * len(steps)
print(ans)