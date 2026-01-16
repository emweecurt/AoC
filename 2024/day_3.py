import os

input = ""
with open('input_3.txt') as file :
    input = file.readlines()
input_clean = [x.rstrip() for x in input]

input_string = input_clean[0] + input_clean[1] + input_clean[2] + input_clean[3] + input_clean[4] + input_clean[5] 
test_string = "xmul(2,4)&mul[3,7]!^don't()_mul(5,5)+mul(32,64](mul(11,8)undo()don't()don't()?mul(8,5))mul(1,2)do()mul(2,3)"
input_split = input_string.split('mul(')[0:]

# Part 1

input_split_trim = [x.split(')')[0] for x in input_split]
input_split_clean = [x for x in input_split_trim if x.split(',')[0].isnumeric() and x.split(',')[1].isnumeric()]

first_num = [int(x.split(',')[0]) for x in input_split_clean]
second_num = [int(x.split(',')[1]) for x in input_split_clean]

mult = [x*y for x,y in zip(first_num, second_num)]
total = sum(mult)

# Part 2

do_index = [x.rfind('do()') for x in input_split]
dont_index = [x.rfind('don\'t()') for x in input_split]

do_index.insert(0, -1)
do = do_index[:-1]

dont_index.insert(0, -1)
dont = dont_index[:-1]

state = True
states = []
for i in range(0, len(input_split)) :
    if do[i] > dont[i] :
        state = True
    elif dont[i] > do[i]:
        state = False

    states.append(state)

enabled = [x for x, state in zip(input_split, states) if state]

enabled_trim = [x.split(')')[0] for x in enabled]
enabled_clean = [x for x in enabled_trim if x.split(',')[0].isnumeric() and x.split(',')[1].isnumeric()]

first_num = [int(x.split(',')[0]) for x in enabled_clean]
second_num = [int(x.split(',')[1]) for x in enabled_clean]

mult = [x*y for x,y in zip(first_num, second_num)]
total = sum(mult)
print(total)


