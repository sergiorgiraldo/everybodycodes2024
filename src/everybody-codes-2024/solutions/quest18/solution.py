# puzzle prompt: https://everybody.codes/event/2024/quests/18

import time
from collections import deque

from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2024
    _quest = 18

    _is_debugging = False

    def Parse(self, input):
        H, W = len(input), len(input[0])

        channels = {
            complex(x, y)
            for y, row in enumerate(input)
            for x, c in enumerate(row)
            if c in ".P"
        }

        palms = {
            complex(x, y)
            for y, row in enumerate(input)
            for x, c in enumerate(row)
            if c == "P"
        }

        starts = {
            complex(x, y)
            for y, row in enumerate(input)
            for x, c in enumerate(row)
            if c == "." and (x in (0, W - 1) or y in (0, H - 1))
        }        

        wells = {
            complex(x, y)
            for y, row in enumerate(input)
            for x, c in enumerate(row)
            if c == "."
        }

        return channels, palms, starts, wells

    def WalkTheFarm(self, starts, channels):
        directions = (1, -1, 1j, -1j)

        queue = deque((start, 0) for start in starts)
        distances = {start: 0 for start in starts}

        while queue:
            position, distance = queue.popleft()

            for direction in directions:
                candidate = position + direction

                if candidate in channels and candidate not in distances:
                    distances[candidate] = distance + 1
                    queue.append((candidate, distance + 1))

        return distances

    def WaterTrees(self, input):
        channels, palms, starts, _ = self.Parse(input)

        distances = self.WalkTheFarm(starts, channels)

        return max(distances[palm] for palm in palms)

    # i dont have to go all the channels, i can optimize using the palms as the starting point
    # the distance from a well to a palm is identical to the distance from that palm to the well :)
    def DigWell(self, input):
        channels, palms, _, wells = self.Parse(input)

        total = {well: 0 for well in wells}

        for palm in palms:
            distances = self.WalkTheFarm([palm], channels)

            for well in wells:
                total[well] += distances[well]

        return min(total.values())

    def pt1(self, input):
        self.debug(input)

        return self.WaterTrees(input)

    def pt2(self, input):
        self.debug(input)

        return self.WaterTrees(input)

    def pt3(self, input):
        self.debug(input)

        return self.DigWell(input)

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
