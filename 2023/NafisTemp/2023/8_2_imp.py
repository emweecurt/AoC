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
# print(steps)

lines = lines[2:]

map = {}
curr = []

for line in lines:
    res = re.match(r"(.*) = \((.*), (.*)\)", line)
    groups = res.groups()
    map[groups[0]] = (groups[1], groups[2])

    if groups[0][-1] == 'A':
        curr.append(groups[0])



mapForOneIteration = {}
for entry in map:
    a = entry
    for step in steps:
        indexToTake = 0 if step == 'L' else 1
        a = map[a][indexToTake]
    mapForOneIteration[entry] = a

# print(mapForOneIteration)

print(curr)



for c in curr:
    print("testing", c)
    for time in range(1, 1000):
        c = mapForOneIteration[c]
        if c[-1] == 'Z':
            print("  found", c, "after", time)

# while True:
#     if times % 10000 == 0:
#         print(times)
    # print(curr)
    # for step in steps:
    #     indexToTake = 0 if step == 'L' else 1
    #     for i in range(0, len(curr)):
    #         curr[i] = map[curr[i]][indexToTake]

    # foundNonEnding = False
    # for i in range(0, len(curr)):
    #     curr[i] = mapForOneIteration[curr[i]]
    #     if not foundNonEnding and curr[i][-1] != 'Z':
    #         foundNonEnding = True

    # times += 1

    # if not foundNonEnding:
    #     break

# ans = times * len(steps)

# print(ans)

print("num steps:", len(steps))