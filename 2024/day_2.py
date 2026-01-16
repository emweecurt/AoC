import os

input = ""
with open('input_2.txt') as file :
    input = file.readlines()
input_clean = [x.rstrip() for x in input]

input_list =  [x.split() for x in input_clean]

# Part 1

safe_count = 0
for row in input_list:
    row_vals = [int(x) for x in row]
    inc = all(i < j for i, j in zip(row_vals, row_vals[1:]))
    dec = all(i > j for i, j in zip(row_vals, row_vals[1:]))

    if inc or dec:
        small_diff = all(abs(i-j) <= 3 for i, j in zip(row_vals, row_vals[1:]))
        if small_diff:
            safe_count = safe_count + 1

print(safe_count)

# Part 2

def check_safe(row_vals):
    inc = all(i < j for i, j in zip(row_vals, row_vals[1:]))
    dec = all(i > j for i, j in zip(row_vals, row_vals[1:]))

    if inc or dec:
        small_diff = all(abs(i-j) <= 3 for i, j in zip(row_vals, row_vals[1:]))
        if small_diff:
            return(True)
    
    return(False)

safe_count = 0
for row in input_list:
    row_vals = [int(x) for x in row]
    safe = check_safe(row_vals)
    if safe:
        safe_count = safe_count + 1
    else:
        for i in range(len(row_vals)):
            trim_safe = False
            row_trim = row_vals[:]
            del row_trim[i]
            trim_safe = check_safe(row_trim)
            if trim_safe:
                safe_count = safe_count + 1
                break

print(safe_count)