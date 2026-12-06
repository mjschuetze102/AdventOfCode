from collections import defaultdict
import re


num = 0
with open("/home/user/Downloads/advent.txt") as file:
    while (line := file.readline().strip()):
        indexes = defaultdict(list)
        for index, char in enumerate(line):
            if char != "?":
                indexes[char].append(index)

        count = len(set(line.replace("?", "")))

        if count == 0:
            num += 1
            continue

        while len(idxs := [i for _ in indexes.values() for i in {x % count for x in _}]) != len(set(idxs)):
            count += 1

        num += count    

print(num)
