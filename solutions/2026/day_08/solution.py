# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2026/day/8

from ...base import StrSplitSolution, answer
import sys
from collections import deque

sys.setrecursionlimit(10000)


class Solution(StrSplitSolution):
    _year = 2026
    _day = 8

    # @answer(1234)
    def part_1(self) -> int:
        seed = self.input[0].split()[-1]
        pwd_start = int(self.input[1].split()[-1])
        pwd_len = int(self.input[2].split()[-1])
        step = 1
        while len(seed) <= pwd_start + pwd_len:
            seed += seed[step - 1 : step * 2 - 1][::-1]
            step += 1
        return seed[pwd_start - 1 : pwd_start + pwd_len - 1]

    # @answer(1234)
    def part_2(self) -> int:
        ans = 0
        return ans
