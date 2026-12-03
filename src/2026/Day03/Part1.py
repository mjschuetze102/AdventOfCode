grid = []
with open("/home/user/Downloads/advent.txt") as file:
    for line in file:
        grid.append(list(line.strip()))

def number_of_matches(grid, row, col):
    height, width = len(grid), len(grid[0])

    matches = 0
    for i in range(1, min(height - row, width - col)):
        coords = [[row, col + i], [row + i, col], [row + i, col + i]]
        
        if all(grid[coord[0]][coord[1]] == "#" for coord in coords):
            matches += 1

    return matches


num = 0
for row in range(len(grid)):
    for col in range(len(grid[0])):
        if grid[row][col] == "#":
            num += number_of_matches(grid, row, col)

print(num)
