import os

input = ""
with open('input_5.txt') as file :
    input = file.readlines()
input_clean = [x.rstrip() for x in input]

seeds = input_clean[0].split(' ')[1:]

# map_end = 1
# ends = []
# while map_end :
#     map_end = input_clean.index('', map_end+1)
#     ends.append(map_end)

# [46, 79, 106, 135, 165, 205]
seed_soil = input_clean[3:46]
soil_fert = input_clean[48:79]
fert_wat = input_clean[81:106]
wat_light = input_clean[108:135]
light_temp = input_clean[137:165]
temp_hum = input_clean[167:205]
hum_loc = input_clean[207:]

# input = ""
# with open('test_5.txt') as file :
#     input = file.readlines()
# input_clean = [x.rstrip() for x in input]

# seeds = input_clean[0].split(' ')[1:]
# seed_soil = input_clean[3:5]
# soil_fert = input_clean[7:10]
# fert_wat = input_clean[12:16]
# wat_light = input_clean[18:20]
# light_temp = input_clean[22:25]
# temp_hum = input_clean[27:29]
# hum_loc = input_clean[31:]

map = [544894922]
maps = [seed_soil, soil_fert, fert_wat, wat_light, light_temp, temp_hum, hum_loc]

for map_type in maps :
    for i in range(0, len(map)) :
        seed = int(map[i])
        for line in map_type :
            line_sp = line.split(' ')
            dest = int(line_sp[0])
            source = int(line_sp[1])
            length = int(line_sp[2])

            if (seed >= source) and (seed <= source + length) :
                map[i] = dest + (seed - source)

# part 2

# seeds = input_clean[0].split(' ')[1:]
# seed_rg = [seeds[0:2], seeds[2:4], seeds[4:6], seeds[6:8], seeds[8:10], seeds[10:12], seeds[12:14], seeds[14:16], seeds[16:18], seeds[18:20]]

# # start_vals = [i for i in range(0, 544894922)]
# start_vals = [100000, 250, 529571705, 78920983]
# map = start_vals
# maps_back = [hum_loc, temp_hum, light_temp, wat_light, fert_wat, soil_fert, seed_soil]

# print(seed_rg)
# for i in range(0, len(map)) :
#     seed = int(map[i])
#     if i % 100000 == 0 :
#             print(i)
        
#     for map_type in maps_back :
        
#         for line in map_type :
#             line_sp = line.split(' ')
#             dest = int(line_sp[1])
#             source = int(line_sp[0])
#             length = int(line_sp[2])

#             if (seed >= source) and (seed < source + length) :
#                 map[i] = dest + (seed - source)

#             if map_type == seed_soil :
#                 for pair in seed_rg :
#                     lower = int(pair[0])
#                     upper = lower + int(pair[1])

#                     if (map[i] >= lower) and (map[i] < upper) :
#                         print(start_vals[i])
#                         exit()

                        
