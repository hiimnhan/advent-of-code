# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2026/day/7

from ...base import StrSplitSolution, answer
import sys
from collections import defaultdict, deque

sys.setrecursionlimit(10000)


class Solution(StrSplitSolution):
    _year = 2026
    _day = 7

    # @answer(1234)
    def part_1(self) -> int:
        locations = defaultdict()
        unvisited = deque()
        # get known locations first
        for i, line in enumerate(self.input):
            line = line.split()
            if "at" in line:
                t, location = line[0], line[-1]
                a, b = location.split(",")
                locations[t] = (int(a), int(b))
            else:
                unvisited.append(i)
        while len(unvisited):
            i = unvisited.popleft()
            line = self.input[i].split()
            if "from" in line:
                t, location, f = line[0], line[2], line[-1]
                if f in locations:
                    a, b = location.split(",")
                    a, b = int(a), int(b)
                    x, y = locations[f]
                    if t == "SHOVEL":
                        return x + a, y + b
                    locations[t] = (x + a, y + b)
                else:
                    unvisited.append(i)
                    continue
            elif "between" in line:
                t, f1, f2 = line[0], line[-3], line[-1]
                if f1 not in locations or f2 not in locations:
                    unvisited.append(i)
                    continue
                else:
                    x1, y1 = locations[f1]
                    x2, y2 = locations[f2]
                    x, y = (x1 + x2) // 2, (y1 + y2) // 2
                    if t == "SHOVEL":
                        return x, y
                    else:
                        locations[t] = (x, y)

        return 0

    # @answer(1234)
    def part_2(self) -> int:

        return 0
