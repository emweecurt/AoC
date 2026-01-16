import os

input = ""
with open('input_2.txt') as file :
    input = file.readlines()
input_clean = [x.rstrip() for x in input]

imp_games_red = []
imp_games_green = []
imp_games_blue = []
for i in range(0, len(input_clean)) :
    game = input_clean[i]

    reds = 0
    while reds >= 0 :
        reds = int(game.find('red', reds + 1))

        if reds > 0 :
            num_reds = game[reds-3:reds]
    
            if int(num_reds) > 12 :
                imp_games_red.append(int(game.split(' ')[1][:len(game.split(' ')[1])-1]))

    greens = 0
    while greens >= 0 :
        greens = int(game.find('green', greens + 1))

        if greens > 0 :
            num_greens = game[greens-3:greens]
    
            if int(num_greens) > 13 :
                imp_games_green.append(int(game.split(' ')[1][:len(game.split(' ')[1])-1]))

    blues = 0
    while blues >= 0 :
        blues = int(game.find('blue', blues + 1))

        if blues > 0 :
            num_blues = game[blues-3:blues]
    
            if int(num_blues) > 14 :
                imp_games_blue.append(int(game.split(' ')[1][:len(game.split(' ')[1])-1]))
    
imp_games = imp_games_red + imp_games_green + imp_games_blue
imp_games = set(imp_games)

sum(imp_games)
sum(range(1, 101)) - sum(imp_games)


max_red = [0]*100
max_green = [0]*100
max_blue = [0]*100

for i in range(0, len(input_clean)) :
    game = input_clean[i]

    red_ind = 0
    red_max = 0
    while red_ind >= 0 :
        red_ind = int(game.find('red', red_ind + 1))

        if red_ind > 0 :
            red_val = int(game[red_ind-3:red_ind])
    
            if red_val > red_max :
                red_max = red_val
                max_red[i] = red_max

    green_ind = 0
    green_max = 0
    while green_ind >= 0 :
        green_ind = int(game.find('green', green_ind + 1))

        if green_ind > 0 :
            green_val = int(game[green_ind-3:green_ind])
    
            if green_val > green_max :
                green_max = green_val
                max_green[i] = green_max

    blue_ind = 0
    blue_max = 0
    while blue_ind >= 0 :
        blue_ind = int(game.find('blue', blue_ind + 1))

        if blue_ind > 0 :
            blue_val = int(game[blue_ind-3:blue_ind])
    
            if blue_val > blue_max :
                blue_max = blue_val
                max_blue[i] = blue_max

sum([a*b*c for a,b,c in zip(max_red, max_green, max_blue)])
