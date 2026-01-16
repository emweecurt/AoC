import os

input = ""
with open('input_1.txt') as file :
    input = file.readlines()
input_clean = [x.rstrip() for x in input]

# Part 1
first_list = [int(x.split()[0]) for x in input_clean]
second_list = [int(x.split()[1]) for x in input_clean]

first_list.sort()
second_list.sort()

diff = [abs(first - second) for first, second in zip(first_list, second_list)]

print(sum(diff))

# Part 2
total = 0
for item in first_list :
    factor = second_list.count(item)
    total = total + factor*item

print(total)
