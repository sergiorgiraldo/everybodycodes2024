# puzzle prompt: https://everybody.codes/event/2024/quests/13

import time

from ..base.everybodycodes import *


class Solution(InputAsLinesSolution):
    _year = 2024
    _quest = 13

    _is_debugging = False

    def Parse(self, input):
        grid = {
            (i, j): c
            for i, line in enumerate(input)
            for j, c in enumerate(line)
            if c not in "# "
        }

        starts = [k for k, v in grid.items() if v == "S"]
        end = next(k for k, v in grid.items() if v == "E")

        grid = {k: int(v) if v.isnumeric() else 0 for k, v in grid.items()}

        return grid, starts, end

    def GetAdjacentPoints(self, point):
        i, j = point

        return [(i - 1, j), (i, j - 1), (i, j + 1), (i + 1, j)]

    def GetPossiblePositions(self, grid, point):
        return [
            candidate
            for candidate in self.GetAdjacentPoints(point)
            if candidate in grid
        ]

    def Heuristic(self, a, b):
        return min(
            abs(a - b), abs(10 - a + b), abs(10 - b + a)
        )  # 10 is the number of levels

    def ScapeTheMaze(self, input):
        grid, starts, end = self.Parse(input)

        costs = {point: 1_000_000 for point in grid}  # big enough
        costs[end] = 0

        candidates = set(self.GetPossiblePositions(grid, end))

        while candidates:
            new_candidates = set()

            for point in candidates:
                candidates = self.GetPossiblePositions(grid, point)
                new_cost = min(
                    [
                        costs[candidate]
                        + self.Heuristic(grid[point], grid[candidate])
                        + 1
                        for candidate in candidates
                    ]
                    or [1_000_000]
                )

                if new_cost < costs[point]:
                    costs[point] = new_cost
                    new_candidates.update(candidates)

            candidates = new_candidates

        return min(costs[start] for start in starts)

    def pt1(self, input):
        self.debug(input)

        return self.ScapeTheMaze(input)

    def pt2(self, input):
        self.debug(input)

        return self.ScapeTheMaze(input)

    def pt3(self, input):
        self.debug(input)

        return self.ScapeTheMaze(input)

    def part_1(self):
        start_time = time.time()

        res = self.pt1(self.input)

        end_time = time.time()

        self.solve("1", res, (end_time - start_time))

    def part_2(self):
        start_time = time.time()

        res = self.pt2(self.input)

        end_time = time.time()

        self.solve("2", res, (end_time - start_time))

    def part_3(self):
        start_time = time.time()

        res = self.pt3(self.input)

        end_time = time.time()

        self.solve("3", res, (end_time - start_time))


if __name__ == "__main__":
    solution = Solution(1)
    solution.part_1()

    solution = Solution(2)
    solution.part_2()

    solution = Solution(3)
    solution.part_3()
