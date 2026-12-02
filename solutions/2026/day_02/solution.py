# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2026/day/2

from ...base import TextSolution, answer
import sys

sys.setrecursionlimit(10000)


class Solution(TextSolution):
    _year = 2026
    _day = 2
    PATTERN = {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

    # @answer(1234)
    def part_1(self) -> int:
        ans = 0
        prevPos = 0

        for _, w in enumerate(self.input):
            dis = (self.PATTERN[w] - prevPos) % 6
            ans += dis if dis != 0 else 6
            prevPos = self.PATTERN[w]
        return ans

    # @answer(1234)
    def part_2(self) -> int:
        newinput = ""
        for colour in "rvbgyo":
            newinput += colour * self.input.count(colour)
        self.input = newinput
        return self.part_1()
