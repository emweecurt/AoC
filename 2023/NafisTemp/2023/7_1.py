import sys
sys.path.insert(0, '../')

import re


import aoc
import grid
import point

import functools

cardVals = {'A': 14, 'K': 13, 'Q': 12, 'J': 11, 'T': 10, '9': 9, '8': 8, '7': 7, '6': 6, '5': 5, '4': 4, '3': 3, '2': 2}

def score(cards):
    counts = {}
    for card in cards:
        if card not in counts:
            counts[card] = 1
        else:
            counts[card] += 1
    
    countsValues = counts.values()
    
    if max(countsValues) == 5:
        return 7
    if max(countsValues) == 4:
        return 6
    if 3 in countsValues and 2 in countsValues:
        return 5
    if 3 in countsValues:
        return 4
    
    numPairs = len([x for x in countsValues if x == 2])
    if numPairs == 2:
        return 3
    if numPairs == 1:
        return 2
    
    return 1

def compareHands(handBid1, handBid2):
    hand1 = handBid1[0]
    hand2 = handBid2[0]

    hand1Score = score(hand1)
    hand2Score = score(hand2)

    if hand1Score < hand2Score:
        return -1
    if hand1Score > hand2Score:
        return 1
    
    for i in range(0, len(hand1)):
        if cardVals[hand1[i]] < cardVals[hand2[i]]:
            return -1
        elif cardVals[hand1[i]] > cardVals[hand2[i]]:
            return 1
    
    return 0

# PART 1: 21m

# input = aoc.readInputRaw('input7.txt')
lines = aoc.readInputLines('input7.txt')

hands = []

for line in lines:
    hand, bid = line.split()
    hand = list(hand)
    bid = int(bid)

    hands.append((hand, bid))

hands = sorted(hands, key=functools.cmp_to_key(compareHands))

print(hands)

ans = 0
multiplier = 1
for handBid in hands:
    ans += handBid[1] * multiplier
    multiplier += 1

print(ans)