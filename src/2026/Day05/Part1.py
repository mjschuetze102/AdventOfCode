import itertools
import re


OPERATIONS = {
    re.compile(r"\[(\d)\]"): lambda num, m: num + m.group(1),
    re.compile(r"\[\*(\d)\]"): lambda num, m: str(int(num) * int(m.group(1))),
    re.compile(r"\[/(\d)\]"): lambda num, m: str(int(num) // int(m.group(1))),
    re.compile(r"\[(\d)->(\d)\]"): lambda num, m: num.replace(m.group(1), m.group(2)),
    re.compile(r"\[oct\]"): lambda num, m: format(int(num), "o"),
    re.compile(r"\[bksp\]"): lambda num, m: num[:-1] or "0"
}


values = set()
instructions = []
with open("/home/user/Downloads/advent.txt") as file:
    line = file.readline().strip().split(" ")

    for i in range(1, 4):
        combinations = list(itertools.product(line, repeat=i))

        for combo in combinations:
            num = "0"

            for instruction in combo:
                for pattern, action in OPERATIONS.items():
                    if match := pattern.fullmatch(instruction):
                        num = action(num, match)
                        break

            values.add(int(num))

print(sum(values))
