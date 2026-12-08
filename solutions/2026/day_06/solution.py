# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2026/day/6

from ...base import StrSplitSolution, answer
import sys
from collections import defaultdict

sys.setrecursionlimit(10000)


class Solution(StrSplitSolution):
    _year = 2026
    _day = 6

    # @answer(1234)
    def part_1(self) -> int:
        graph = defaultdict(set)
        for line in self.input:
            start, connections = line.split("-")
            for c in connections.split(","):
                graph[start].add(c)
                graph[c].add(start)
        corners = {node for node in graph if len(graph[node]) == 2}
        seen = corners.copy()

        while corners:
            centre = corners
            corners = {neighbor for node in corners for neighbor in graph[node]} - seen
            seen.update(corners)
        return centre.pop()

    # @answer(1234)
    def part_2(self) -> int:
        ans = 0
        return ans
