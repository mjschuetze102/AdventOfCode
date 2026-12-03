distance = 0
index = 0
markers = list("roygbv")

with open("/home/user/Downloads/advent.txt") as file:
    for instruction in list(file.readline().strip()):
        distance += 1
        index = (index + 1) % len(markers)

        while (markers[index] != instruction):
            distance += 1
            index = (index + 1) % len(markers)

print(distance)
