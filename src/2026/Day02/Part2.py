from collections import defaultdict

instructions = defaultdict(int)

with open("/home/user/Downloads/advent.txt") as file:
    for instruction in list(file.readline().strip()):
        instructions[instruction] += 1

distance = 0
index = 0
markers = list("roygbv")

while instructions:
    distance += len(markers) * instructions.pop(markers[index])

    if not instructions:
        break

    distance += 6
    while markers[index] not in instructions:
        index = (index - 1) % len(markers)
        distance -= 1

    instructions[markers[index]] -= 1

print(distance)
