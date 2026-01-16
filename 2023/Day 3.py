# iterate through cells around index
#     if row & col not out of bounds
#         check not a . check not in range(0, 10)
#             parse and add number to running sum

import re


input = ""
with open('input_3.txt') as file :
    input = file.readlines()
input_clean = [x.rstrip() for x in input]

digit_starts = []
digit_ends = []
digit_vals = []
star_locs = []

sum = 0
for i in range(0, len(input_clean)) :
    loc = [m.start() for m in re.finditer('\d+', input_clean[i])]
    loc_star = [m.start() for m in re.finditer('\*', input_clean[i])]
    sub_ends = []
    sub_vals = []
    for k in loc :
        n = k+1
        num = int(input_clean[i][k])
        while(n < len(input_clean[i]) and input_clean[i][n].isdigit()):
            num = 10*num + int(input_clean[i][n])
            n += 1
        sub_vals.append(num)
        sub_ends.append(n-1)
    digit_starts.append(loc)
    digit_ends.append(sub_ends)
    digit_vals.append(sub_vals)
    star_locs.append(loc_star)

gear_sum = 0
all_found = []

for row in range(0, len(star_locs)) :
   for col in star_locs[row] :
        found = 0
        found_vals = []
        found_ind = []
        # print(row, ' ', col)
        
        for i in range(row-1, row+2) :
            for j in range(col-1, col+2) :
                for k in range(0, len(digit_starts[i])) :
                    start = digit_starts[i][k]
                    end = digit_ends[i][k]

                    # print(i, ' ', j)
                    # print(start, ' ', end, ' ', digit_vals[i][k])

                    if((j >= start) and (j <= end)) :
                        print('found!')
                        if [start, i] not in found_ind:
                            found = found + 1
                            found_vals.append(digit_vals[i][k])
                            found_ind.append([start, i])
                        # print(digit_vals[i][k])
        print(found_vals)
        if len(found_vals) == 2 :
            gear = found_vals[0]*found_vals[1]
            gear_sum = gear_sum + gear



    # sym = False
    # for j in range(k-1,n+1):
    #   for m in range(i-1,i+2):
    #     print(m,j)
    #     if (m >= 0 and m < len(input_clean) and j >= 0 and j < len(input_clean[i])):
    #       if((not input_clean[m][j].isdigit()) and (input_clean[m][j] != ".")):
    #          sym = True
    #          print(num)
    # if sym:
    #   sum = sum + num

print(sum)
