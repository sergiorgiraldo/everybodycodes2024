# puzzle prompt: https://everybody.codes/event/2024/quests/2

import time
import re
from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2024
    _quest = 2

    _is_debugging = False

    def Parse(self, input, part):
        if part == 1:
            words = input[0].split(":")[1].split(",")
            helmet = input[2]

            return words, helmet

        if part == 2:
            words = input[0].split(":")[1].split(",")
            shields = input[2:]

            return words, shields

    #always use regex when you can
    def GetRunicWords(self, input):
        words, helmet = self.Parse(input, 1)
        res = 0
        
        for word in words:
            matches = re.findall(re.escape(word), helmet)
            res += len(matches)

        return res
    
    def GetRunicSymbols(self, input):
        words, shields = self.Parse(input, 2)
        res = 0

        for shield in shields:
            positions = set()

            for word in words:
                for pattern in (word, word[::-1]):
                    start = 0

                    while (idx := shield.find(pattern, start)) != -1:
                        positions.update(range(idx, idx + len(pattern)))
                        start = idx + 1

            res += len(positions)

        return res

    def pt1(self, input):
        self.debug(input)

        return self.GetRunicWords(input)

    def pt2(self, input):
        self.debug(input)

        return self.GetRunicSymbols(input)

    def pt3(self, input):
        self.debug(input)

        res = 0

        return res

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

        # self.solve("3", res, (end_time - start_time))


if __name__ == "__main__":
    solution = Solution(1)
    solution.part_1()

    solution = Solution(2)
    solution.part_2()

    # solution = Solution(3)
    # solution.part_3()
