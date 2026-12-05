import itertools


grid = []
with open("/home/user/Downloads/advent.txt") as file:
    for line in file:
        grid.append(list(line.strip()))

def number_of_matches(grid, row, col):
    height, width = len(grid), len(grid[0])

    matches = 0

    for i, j in itertools.product(range(row + 1, height), range(col, width)):
        x = ((row + i) - (col - j)) / 2
        y = ((col + j) + (row - i)) / 2

        coords = [[i, j],
                  [int(-col + x + y), int( row - x + y)],
                  [int(-row + x + x), int(-col + y + y)]]
        
        if not all(0 <= coord[0] < height and 0 <= coord[1] < width for coord in coords):
            continue

        if all(grid[coord[0]][coord[1]] == "#" for coord in coords):
            matches += 1

    return matches


num = 0
for row in range(len(grid)):
    for col in range(len(grid[0])):
        if grid[row][col] == "#":
            num += number_of_matches(grid, row, col)

print(num)
