import os

input = ""
with open('input_6.txt') as file :
    input = file.readlines()
input_clean = [x.rstrip() for x in input]

times = [int(x) for x in input_clean[0].split('     ')[1:]]
dists = [int(x) for x in input_clean[1].split('  ')[1:]]

num_options = [0]*4

for i in range(0, len(times)) :
    time = times[i]
    record = dists[i]

    for sec in range(0, time+1) :
        speed = sec 
        run_time = time - sec
        dist_trav = speed*run_time
        if dist_trav > record :
            num_options[i] = num_options[i] + 1

# PART 2
            
time = 49877895
record = 356137815021882

for sec in range(0, time+1) :
    speed = sec 
    run_time = time - sec
    dist_trav = speed*run_time
    if dist_trav > record :
        start_win = sec
        break

for sec in range(time+1, 0, -1) :
    speed = sec 
    run_time = time - sec
    dist_trav = speed*run_time
    if dist_trav > record :
        end_win = sec
        break

num_opt = end_win - start_win + 1
