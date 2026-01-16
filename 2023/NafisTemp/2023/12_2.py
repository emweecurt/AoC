import sys
sys.path.insert(0, '../')

import re


import aoc
import grid
import point

from itertools import combinations_with_replacement


# PART 1
ans = 0


# input = aoc.readInputRaw('input12.txt')
lines = aoc.readInputLines('input12.txt')
lines = [l.rstrip() for l in lines]

# # # # def generateBaseline(nums):
# # # #     return '.'.join(['#' * n for n in nums])

# # # # def getArrangements(conditions, nums):
# # # #     ret = 0

# # # #     baseline = generateBaseline(nums)
# # # #     numToAdd = len(conditions) - len(baseline)
# # # #     print("  numToAdd", numToAdd)

# # # #     locsToAdd = [0, len(baseline) - 1]
# # # #     for cIndex in range(len(baseline)):
# # # #         c = baseline[cIndex]
# # # #         if c == ".":
# # # #             locsToAdd.append(cIndex)
    
# # # #     for combo in combinations_with_replacement(locsToAdd, numToAdd):
# # # #         generatedStr = baseline
# # # #         for i in combo:
# # # #             generatedStr = generatedStr[:i] + "." + generatedStr[i:]
# # # #             if doesMatch(conditions, generatedStr):
# # # #                 ret += 1

# # # #     return ret
        

# # # # def doesMatch(pattern, s):
# # # #     if len(pattern) != len(s):
# # # #         return False
    
# # # #     for i in range(len(pattern)):
# # # #         if pattern[i] == '?':
# # # #             continue
# # # #         if pattern[i] != s[i]:
# # # #             return False
    
# # # #     return True


# # def isStatePossible(conditions, nums):
# #     hashGroups = [s for s in conditions.split(".") if len(s) > 0]
# #     if len(hashGroups) > len(nums):
# #         return False
    
# #     # # hashGroupIndex = 0
# #     # # for n in nums:
# #     # #     if hashGroupIndex >= len(hashGroups):
# #     # #         break
# #     # #     if n < len(hashGroups[hashGroupIndex]):
# #     # #         # good
# #     # #         hashGroupIndex += 1

# #     nIndex = 0
# #     for hashGroup in hashGroups:
# #         if nIndex == len(nums):
# #             break

# #         if nums[nIndex] <= len(hashGroup):
# #             # good
# #             nIndex += 1
    
# #     if nIndex != len(nums):
# #         return False
    
# #     return True

# # def getArrangements(conditions, nums):
# #     if not isStatePossible(conditions, nums):
# #         return 0
    
# #     #     # . # # # # # . # #
# #     if '?' not in conditions:
# #         hashGroups = [s for s in conditions.split(".") if len(s) > 0]
# #         if len(hashGroups) != len(nums):
# #             return 0
# #         for i in range(len(nums)):
# #             if nums[i] != len(hashGroups[i]):
# #                 return 0
# #         return 1
    
# #     return getArrangements(conditions.replace('?', '.', 1), nums) + getArrangements(conditions.replace('?', '#', 1), nums)

def getMemoId(pos, currGroupLen, remainingNums):
    return "|".join([str(pos), str(currGroupLen), str(remainingNums)])

def getArrangements(conditions, nums):
    memo = {}
    return getArrangementsHelper(conditions, 0, 0, nums, memo)

def getArrangementsHelper(conditions, pos, currGroupLen, remainingNums, memo):
    memoId = getMemoId(pos, currGroupLen, remainingNums)
    if memoId in memo:
        return memo[memoId]
    
    # base case: reached the end
    if pos == len(conditions):
        # print("  reached base case; remaining nums", remainingNums)
        if currGroupLen > 0:
            # must try ending the current group
            if len(remainingNums) == 0 or currGroupLen != remainingNums[0]:
                return 0
            
            currGroupLen = 0
            remainingNums = remainingNums[1:]

        # successfully created all groups?
        if len(remainingNums) == 0:
            return 1
        else:
            return 0
        
    currChar = conditions[pos]
    # print(  "checking pos", pos, "char is", currChar)

    # for '.': try ending the current group
    resIfPeriod = 0
    if currGroupLen == 0:
        # no current group, so just continue
        resIfPeriod = getArrangementsHelper(conditions, pos+1, 0, remainingNums, memo)
        memo[getMemoId(pos+1, 0, remainingNums)] = resIfPeriod
    elif currGroupLen == remainingNums[0]:
        # current group is the correct length, so end the group and continue
        resIfPeriod = getArrangementsHelper(conditions, pos+1, 0, remainingNums[1:], memo)
        memo[getMemoId(pos+1, 0, remainingNums[1:])] = resIfPeriod
    
    if currChar == '.':
        return resIfPeriod

    resIfPound = 0
    if len(remainingNums) > 0 and currGroupLen != remainingNums[0]:
        # current group can be expanded; expand it and continue
        resIfPound = getArrangementsHelper(conditions, pos+1, currGroupLen+1, remainingNums, memo)
        memo[getMemoId(pos+1, currGroupLen+1, remainingNums)] = resIfPound

    if currChar == '#':
        return resIfPound
    
    # if it's a "?", try both
    return resIfPeriod + resIfPound

for i in range(len(lines)):
    # print("line", i)
    line = lines[i]
    conditions, nums = line.split()
    nums = [int(n) for n in nums.split(",")]

    # EXPAND INPUT FOR PART 2
    conditions = '?'.join([conditions, conditions, conditions, conditions, conditions])
    nums = nums * 5

    print("line", i, "testing", conditions, nums)
    a = getArrangements(conditions, nums)
    print("  got", a)

    ans += a


print(ans)



# TEST INPUT ANSWERS
# LINES: 1, 16384, 1, 16, 2500, 506250
# TOTAL: 525152