# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2026/day/5

from ...base import TextSolution, answer
import sys

sys.setrecursionlimit(10000)


class Solution(TextSolution):
    _year = 2026
    _day = 5

    # @answer(1234)
    def part_1(self) -> int:
        ans = {0}
        parts = [p for p in self.input.split(" ")]

        def calc(n, p):
            if "oct" in p:
                return int(str(oct(n))[2:])
            elif "bksp" in p:
                if n < 10:
                    return 0
                else:
                    return int(str(n)[:-1])
            elif "->" in p:
                a = p[1]
                b = p[-2]
                return int("".join([b if i == a else i for i in str(n)]))
            elif "/" in p:
                return n // int(p[2:-1])
            elif "*" in p:
                return n * int(p[2:-1])
            else:
                return int(str(n) + str(p[1:-1]))

        for i in parts:
            n = 0
            n = calc(n, i)
            ans.add(n)
            for j in parts:
                n2 = calc(n, j)
                ans.add(n2)
                for k in parts:
                    n3 = calc(n2, k)
                    ans.add(n3)
        return sum(ans)

    # @answer(1234)
    def part_2(self) -> int:
        ans = {0}
        parts = [p for p in self.input.split(" ")]
        visited = set()

        def calc(n, p):
            if "oct" in p:
                return int(str(oct(n))[2:])
            elif "bksp" in p:
                if n < 10:
                    return 0
                else:
                    return int(str(n)[:-1])
            elif "->" in p:
                a = p[1]
                b = p[-2]
                return int("".join([b if i == a else i for i in str(n)]))
            elif "/" in p:
                return n // int(p[2:-1])
            elif "*" in p:
                return n * int(p[2:-1])
            else:
                return int(str(n) + str(p[1:-1]))

        def explore(x):
            visited.add(x)
            for p in parts:
                n = calc(x, p)
                if n > 9999:
                    continue
                ans.add(n)
                if n not in visited:
                    explore(n)

        explore(0)
        return sum(ans)
