import os

input = ""
with open('input_4.txt') as file :
    input = file.readlines()
input_clean = [x.rstrip() for x in input]

# Part 1
xmas_count = 0
for row_ind in range(0, len(input_clean[0])) :
    for col_ind in range(0, len(input_clean)) :
        current = input_clean[row_ind][col_ind]

        # check for start of XMAS
        if current == 'X' :
            # check diag upper left
            if (row_ind - 1) >= 0 and (col_ind - 1) >= 0 and input_clean[row_ind-1][col_ind-1] == 'M':
                if (row_ind - 2) >= 0 and (col_ind - 2) >= 0 and input_clean[row_ind-2][col_ind-2] == 'A':
                    if (row_ind - 3) >= 0 and (col_ind - 3) >= 0 and input_clean[row_ind-3][col_ind-3] == 'S':
                        xmas_count = xmas_count + 1
            # check up
            if (row_ind - 1) >= 0 and input_clean[row_ind-1][col_ind] == 'M':
                if (row_ind - 2) >= 0 and input_clean[row_ind-2][col_ind] == 'A':
                    if (row_ind - 3) >= 0 and input_clean[row_ind-3][col_ind] == 'S':
                        xmas_count = xmas_count + 1

            # check diag upper right
            if (row_ind - 1) >= 0 and (col_ind + 1) < len(input_clean) and input_clean[row_ind-1][col_ind+1] == 'M':
                if (row_ind - 2) >= 0 and (col_ind + 2) < len(input_clean) and input_clean[row_ind-2][col_ind+2] == 'A':
                    if (row_ind - 3) >= 0 and (col_ind + 3) < len(input_clean) and input_clean[row_ind-3][col_ind+3] == 'S':
                        xmas_count = xmas_count + 1

            # check right
            if (col_ind + 1) < len(input_clean) and input_clean[row_ind][col_ind+1] == 'M':
                if (col_ind + 2) < len(input_clean) and input_clean[row_ind][col_ind+2] == 'A':
                    if (col_ind + 3) < len(input_clean) and input_clean[row_ind][col_ind+3] == 'S':
                        xmas_count = xmas_count + 1

            # check diag lower right
            if (row_ind + 1) < len(input_clean[0]) and (col_ind + 1) < len(input_clean) and input_clean[row_ind+1][col_ind+1] == 'M':
                if (row_ind + 2) < len(input_clean[0]) and (col_ind + 2) < len(input_clean) and input_clean[row_ind+2][col_ind+2] == 'A':
                    if (row_ind + 3) < len(input_clean[0]) and (col_ind + 3) < len(input_clean) and input_clean[row_ind+3][col_ind+3] == 'S':
                        xmas_count = xmas_count + 1

            # check down
            if (row_ind + 1) < len(input_clean[0]) and input_clean[row_ind+1][col_ind] == 'M':
                if (row_ind + 2) < len(input_clean[0]) and input_clean[row_ind+2][col_ind] == 'A':
                    if (row_ind + 3) < len(input_clean[0]) and input_clean[row_ind+3][col_ind] == 'S':
                        xmas_count = xmas_count + 1

            # check diag lower left
            if (row_ind + 1) < len(input_clean[0]) and (col_ind - 1) >= 0 and input_clean[row_ind+1][col_ind-1] == 'M':
                if (row_ind + 2) < len(input_clean[0]) and (col_ind - 2) >= 0 and input_clean[row_ind+2][col_ind-2] == 'A':
                    if (row_ind + 3) < len(input_clean[0]) and (col_ind - 3) >= 0 and input_clean[row_ind+3][col_ind-3] == 'S':
                        xmas_count = xmas_count + 1

            # check left
            if (col_ind - 1) >= 0 and input_clean[row_ind][col_ind-1] == 'M':
                if (col_ind - 2) >= 0 and input_clean[row_ind][col_ind-2] == 'A':
                    if (col_ind - 3) >= 0 and input_clean[row_ind][col_ind-3] == 'S':
                        xmas_count = xmas_count + 1

print(xmas_count)

# Part 2
xmas_count = 0
for row_ind in range(0, len(input_clean[0])) :
    for col_ind in range(0, len(input_clean)) :
        current = input_clean[row_ind][col_ind]

        # check for top left of X-MAS
        if current == 'M' :
            if (row_ind + 1) < len(input_clean[0]) and (col_ind + 1) < len(input_clean) and input_clean[row_ind+1][col_ind+1] == 'A':
                if (row_ind + 2) < len(input_clean[0]) and (col_ind + 2) < len(input_clean) and input_clean[row_ind+2][col_ind+2] == 'S':

                    # check from top right
                    if (col_ind + 2) < len(input_clean) and input_clean[row_ind][col_ind+2] == 'M':
                        if (row_ind + 2) < len(input_clean[0]) and input_clean[row_ind+2][col_ind] == 'S':
                            xmas_count = xmas_count + 1

                    elif (col_ind + 2) < len(input_clean) and input_clean[row_ind][col_ind+2] == 'S':
                        if (row_ind + 2) < len(input_clean[0]) and input_clean[row_ind+2][col_ind] == 'M':
                            xmas_count = xmas_count + 1

        if current == 'S' :
            if (row_ind + 1) < len(input_clean[0]) and (col_ind + 1) < len(input_clean) and input_clean[row_ind+1][col_ind+1] == 'A':
                if (row_ind + 2) < len(input_clean[0]) and (col_ind + 2) < len(input_clean) and input_clean[row_ind+2][col_ind+2] == 'M':

                    # check from top right
                    if (col_ind + 2) < len(input_clean) and input_clean[row_ind][col_ind+2] == 'M':
                        if (row_ind + 2) < len(input_clean[0]) and input_clean[row_ind+2][col_ind] == 'S':
                            xmas_count = xmas_count + 1

                    elif (col_ind + 2) < len(input_clean) and input_clean[row_ind][col_ind+2] == 'S':
                        if (row_ind + 2) < len(input_clean[0]) and input_clean[row_ind+2][col_ind] == 'M':
                            xmas_count = xmas_count + 1


print(xmas_count)