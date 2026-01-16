# Constructor methods
def fromString(str, sep = None):
    return fromLines(str.splitlines(), sep)

def fromLines(lines, sep = None):
    grid = []
    for line in lines:
        grid.append(list(line) if sep == None else line.split(sep))
    return grid

def fromFill(width, height, fill):
    return [[fill for x in range(width)] for y in range(height)]

def fromFillFunc(width, height, fillFunc):
    return [[fillFunc(x, y) for x in range(width)] for y in range(height)]

# Basic methods
def width(grid):
    return len(grid[0])

def height(grid):
    return len(grid)

def get(grid, x, y):
    return grid[y][x]

def set(grid, x, y, value):
    grid[y][x] = value

def has(grid, x, y):
    return 0 <= x < width(grid) and 0 <= y < height(grid)

def neighbors4(grid, x, y):
    if not has(grid, x, y):
        print("ERROR: neighbors called on invalid position: " + str(x) + ", " + str(y))
        return []

    candidates = [(x+xDelta, y+yDelta) for xDelta in [-1, 0, 1] for yDelta in [-1, 0, 1] if abs(xDelta) != abs(yDelta)]
    return [(xc, yc) for (xc, yc) in candidates if has(grid, xc, yc)]

def neighbors8(grid, x, y):
    if not has(grid, x, y):
        print("ERROR: neighbors called on invalid position: " + str(x) + ", " + str(y))
        return []

    candidates = [(x+xDelta, y+yDelta) for xDelta in [-1, 0, 1] for yDelta in [-1, 0, 1] if xDelta != 0 or yDelta != 0]
    return [(xc, yc) for (xc, yc) in candidates if has(grid, xc, yc)]

def getColumn(grid, x):
    if x >= width(grid):
        print("ERROR: column", x, "does not exist in grid")
        return []
    
    return [grid[y][x] for y in range(height(grid))]

# Search methods
def find(grid, value):
    locs = []

    for x in range(width(grid)):
        for y in range(height(grid)):
            if grid[y][x] == value:
                locs.append((x, y))

    return locs

# Transform methods

# returns a new grid
# transform is of the form lambda x, y, char: newChar
def map(grid, transform):
    newGrid = []
    for y in range(len(grid)):
        newRow = []
        for x in range(len(grid[y])):
            newRow.append(transform(x, y, grid[y][x]))
        newGrid.append(newRow)
    return newGrid

def reflectX(grid):
    return map(grid, lambda x, y, c: get(grid, len(grid[y]) - x - 1, y))

def reflectY(grid):
    return map(grid, lambda x, y, c: get(grid, x, len(grid) - y - 1))