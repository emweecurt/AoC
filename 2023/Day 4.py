import os

input = ""
with open('input_4.txt') as file :
    input = file.readlines()
input_clean = [x.rstrip() for x in input]

final_win_val = 0
copies = [1]*len(input_clean)
for line_num in range(0, len(input_clean)) :
    line = input_clean[line_num]

    txt_split = line.split('|')
    win_nums = [x for x in txt_split[0].split(':')[1].split(' ') if x != ''] 
    my_nums = [x for x in txt_split[1].split(' ') if x != ''] 

    wins = 0
    win_val = 0
    for num in my_nums :
        if num in win_nums :
            wins = wins + 1
            if wins == 1 :
                win_val = 1
            else :
                win_val = win_val*2
    
    print('wins: ', wins)
    for i in range(line_num + 1, line_num + wins + 1) :
        print('i: ', i)
        copies[i] = copies[i] + copies[line_num]
    

    final_win_val = final_win_val + copies[line_num]
    print(final_win_val)
