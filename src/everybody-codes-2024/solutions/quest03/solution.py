# puzzle prompt: https://everybody.codes/event/2024/quests/3

import time

from ..base.everybodycodes import *


class Solution(InputAsLinesSolution):
    _year = 2024
    _quest = 3

    _is_debugging = False

    # works well with complex numbers
    def Parse(self, input):
        landscape = {
            row + column * 1j: 1 if char == "#" else 0
            for row, line in enumerate(input)
            for column, char in enumerate(line)
        }

        return landscape

    def Dig(self, input, diagonals=False):
        landscape = self.Parse(input)

        res = sum(landscape.values())

        directions = [1, -1, 1j, -1j]

        if diagonals:
            directions.append(1 + 1j)
            directions.append(1 - 1j)
            directions.append(-1 - 1j)
            directions.append(-1 + 1j)

        digging = True
        while digging:
            digging = False

            for point, height in landscape.items():
                if height != 0:
                    candidate = height + 1

                    if all(
                        candidate - landscape.get(point + direction, 0) <= 1
                        for direction in directions
                    ):
                        landscape[point] += 1
                        res += 1
                        digging = True

        return res

    def pt1(self, input):
        self.debug(input)

        return self.Dig(input)

    def pt2(self, input):
        self.debug(input)

        return self.Dig(input)

    def pt3(self, input):
        self.debug(input)

        return self.Dig(input, True)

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
