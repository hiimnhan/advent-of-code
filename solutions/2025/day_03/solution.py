# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2025/day/3

from ...base import StrSplitSolution, answer
import sys
from itertools import combinations

sys.setrecursionlimit(10000)


class Solution(StrSplitSolution):
    _year = 2025
    _day = 3

    # @answer(1234)
    def part_1(self) -> int:
        ans = 0
        for line in self.input:
            nums = [int(x) for x in line]
            combs = list(combinations(nums, 12))
            combs = [int("".join(map(str, p))) for p in combs]
            ans += max(combs)

        return ans

    # @answer(1234)
    def part_2(self) -> int:
        ans = 0
        return ans
