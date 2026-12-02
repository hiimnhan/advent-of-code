# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2026/day/1

from ...base import StrSplitSolution, answer
import sys
import heapq

sys.setrecursionlimit(10000)


class Solution(StrSplitSolution):
    _year = 2026
    _day = 1

    # @answer(1234)
    def part_1(self) -> int:
        counter = {}
        for line in self.input:
            num = int(line)
            if num not in counter:
                counter[num] = 0
            counter[num] += 1

        sort_counter = dict(heapq.nlargest(3, counter.items(), lambda item: item[1]))

        ans = 1

        for item in sort_counter.items():
            print(item)
            ans *= item[0]

        return ans

    # @answer(1234)
    def part_2(self) -> int:
        counter = {}
        for line in self.input:
            num = int(line)
            if num not in counter:
                counter[num] = 0
            counter[num] += 1

        sort_counter = dict(heapq.nsmallest(3, counter.items(), lambda item: item[1]))

        ans = 1

        for item in sort_counter.items():
            print(item)
            ans *= item[0]

        return ans
