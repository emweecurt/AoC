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


# PART 2
ans = 0


# inputRaw = aoc.readInputRaw('input15.txt')
lines = aoc.readInputLines('input15.txt')
lines = [l.rstrip() for l in lines]

line = lines[0]
steps = line.split(',')

boxes = [[] for _ in range(256)]

for step in steps:
    if '=' in step:
        label, num = step.split('=')
        num = int(num)
        boxNum = getHash(label)

        insertIndex = -1
        for i in range(len(boxes[boxNum])):
            if boxes[boxNum][i][0] == label:
                insertIndex = i
                break
        
        if insertIndex >= 0:
            boxes[boxNum][insertIndex] = (label, num)
        else:
            boxes[boxNum].append((label, num))
        
    elif '-' in step:
        label = step[0:-1]
        boxNum = getHash(label)
        
        for i in range(len(boxes[boxNum])):
            if boxes[boxNum][i][0] == label:
                boxes[boxNum] = boxes[boxNum][0:i] + boxes[boxNum][i+1:]
                break
    else:
        print("ERROR")

for boxNum in range(len(boxes)):
    box = boxes[boxNum]
    for slotNum in range(len(box)):
        fl = box[slotNum][1]
        ans += (boxNum + 1) * (slotNum + 1) * fl

print(ans)