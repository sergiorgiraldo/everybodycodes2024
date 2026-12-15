# puzzle prompt: https://everybody.codes/event/2024/quests/1

import time
from collections import Counter
from ..base.everybodycodes import *

class Solution(InputAsStringSolution):
    _year = 2026
    _day = 1

    _is_debugging = False

    def PreparePotions(self, input):
        creatures = Counter(input)

        return creatures["B"] + 3 * creatures["C"] 

    def pt1(self, input):
        self.debug(input)

        res = self.PreparePotions(input)

        return res

    def pt2(self, input):
        self.debug(input)

        res = self.PreparePotions(input)

        return res

    def part_1(self):
        start_time = time.time()

        res = self.pt1(self.input)

        end_time = time.time()

        self.solve("1", res, (end_time - start_time), False)

    def part_2(self):
        start_time = time.time()

        res = self.pt2(self.input)

        end_time = time.time()

        # self.solve("2", res, (end_time - start_time), False)


if __name__ == "__main__":
    solution = Solution()

    solution.part_1()

    # solution.part_2()
