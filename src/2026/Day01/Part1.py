from collections import defaultdict
import math

counts = defaultdict(int)
with open("/home/user/Downloads/advent.txt") as file:
    while (line := file.readline().strip()):
        counts[int(line)] += 1

print(math.prod(sorted(counts, key=counts.get, reverse=True)[:3]))
