# utility methods for points represented as tuples

import math

def create(x, y):
    return (x, y)

# direction methods
def up(point):
    return (point[0], point[1] - 1)

def down(point):
    return (point[0], point[1] + 1)

def left(point):
    return (point[0] - 1, point[1])

def right(point):
    return (point[0] + 1, point[1])

# cardinal direction methods
north = up
south = down
west = left
east = right

# neighbor methods
def neighbors4(point):
    return [up(point), down(point), left(point), right(point)]

def neighbors8(point):
    return [up(point), down(point), left(point), right(point), up(left(point)), up(right(point)), down(left(point)), down(right(point))]

def upNeighbors(point):
    return [up(point), up(left(point)), up(right(point))]

def downNeighbors(point):
    return [down(point), down(left(point)), down(right(point))]

def leftNeighbors(point):
    return [left(point), up(left(point)), down(left(point))]

def rightNeighbors(point):
    return [right(point), up(right(point)), down(right(point))]

# addition
def add(point1, point2):
    return (point1[0] + point2[0], point1[1] + point2[1])

# euclidean distance
def dist(point1, point2):
    math.sqrt((point1[0] - point2[0]) ** 2 + (point1[1] - point2[1]) ** 2)

# manhattan distance
def mDist(point1, point2):
    return abs(point1[0] - point2[0]) + abs(point1[1] - point2[1])