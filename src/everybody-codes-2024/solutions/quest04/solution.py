# puzzle prompt: https://everybody.codes/event/2024/quests/4

import time
from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2024
    _quest = 4

    _is_debugging = False

    def HammerTheNails(self, input, optimize=False):
        if optimize:
            input.sort()
            base = input[len(input)//2]
        else:    
            base = min(input)

        return sum(abs(nail - base) for nail in input)

    def pt1(self, input):
        self.debug(input)

        return self.HammerTheNails(input)

    def pt2(self, input):
        self.debug(input)

        return self.HammerTheNails(input)

    def pt3(self, input):
        self.debug(input)

        return self.HammerTheNails(input, True)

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
    solution = Solution(1, to_int=True)
    solution.part_1()

    solution = Solution(2, to_int=True)
    solution.part_2()

    solution = Solution(3, to_int=True)
    solution.part_3()
