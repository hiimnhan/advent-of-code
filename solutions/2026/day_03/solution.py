# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2026/day/3

from ...base import StrSplitSolution, answer
import sys
from solutions.utils.grid import make_grid
from collections import defaultdict
import math
from itertools import combinations

sys.setrecursionlimit(10000)


class Solution(StrSplitSolution):
    _year = 2026
    _day = 3

    # @answer(1234)
    def part_1(self) -> int:
        ans = 0
        grid = make_grid(self.input)
        R, C = len(grid), len(grid[0])
        points = defaultdict(list)
        for r in range(R):
            for c in range(C):
                if grid[r][c] == "#":
                    points.setdefault((r, c), [])
                    for cc in range(c):
                        dis_from_prev = c - cc
                        if (r, cc) not in points:
                            continue
                        points[(r, cc)].append(dis_from_prev)
        for point in points.items():
            for d in point[1]:
                x, y = point[0]
                new_coord = (x + d, y)
                if new_coord in points and d in points[new_coord]:
                    ans += 1

        return ans

    # @answer(1234)
    def part_2(self) -> int:
        grid = make_grid(self.input)
        pts = {
            (r, c)
            for r, row in enumerate(grid)
            for c, ch in enumerate(row)
            if ch == "#"
        }
        n = 0
        for (r1, c1), (r2, c2) in combinations(pts, 2):
            dr, dc = r2 - r1, c2 - c1
            for s in (1, -1):  # square on either side of the edge
                if (r1 - s * dc, c1 + s * dr) in pts and (
                    r2 - s * dc,
                    c2 + s * dr,
                ) in pts:
                    n += 1
        return n // 4  # each square found once per side
