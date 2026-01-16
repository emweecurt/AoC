import os

input = ""
with open('input_1.txt') as file :
    input = file.readlines()
input_clean = [x.rstrip() for x in input]


list = [1, 2, 3, 4]

total = 0
for i in range(0, len(list)) :
    total = total + list[i]

for i in list :
    print(i)