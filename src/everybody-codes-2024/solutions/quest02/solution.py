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
            runes = input[0].split(":")[1].split(",")
            helmet = input[2]

            return runes, helmet

        if part == 2 or part == 3:
            runes = input[0].split(":")[1].split(",")
            grid = input[2:]

            return runes, grid

    #always use regex when you can
    def GetRunicWords(self, input):
        runes, helmet = self.Parse(input, 1)
        res = 0
        
        for rune in runes:
            matches = re.findall(rune, helmet)
            res += len(matches)

        return res
    
    def GetRunicSymbols(self, input):
        runes, shields = self.Parse(input, 2)
        res = 0

        for shield in shields:
            positions = set()

            for rune in runes:
                for pattern in (rune, rune[::-1]):
                    start = 0

                    while (idx := shield.find(pattern, start)) != -1:
                        positions.update(range(idx, idx + len(pattern)))
                        start = idx + 1

            res += len(positions)

        return res

    def GetRunicScales(self, input):
        runes, scales = self.Parse(input, 3)

        width = len(scales[0])
        height = len(scales)

        found_indices = set()
        
        for rune in runes:
            rune_len = len(rune)

            # iterate over each row
            for row, line in enumerate(scales):                
                if rune_len > width:
                    continue

                for i in range(0, width):
                    section = ""

                    if i + rune_len < width:
                        section = line[i:i + rune_len]
                    else:
                        section = line[i:] + line[:i + rune_len - width]

                    if section == rune or section == rune[::-1]:
                        for j in range(i, i + rune_len):
                            if j >= width:
                                found_indices.add((row, j - width))
                            else:
                                found_indices.add((row, j))

            # iterate over each column
            for col in range(width):
                if rune_len > height:
                    continue

                for i in range(0, height - rune_len + 1):
                    section = ""

                    for w in range(0, rune_len):
                        section += scales[i + w][col]

                    if section == rune or section == rune[::-1]:
                        for j in range(i, i + rune_len):
                            if j >= height:
                                found_indices.add((j - height, col))
                            else:
                                found_indices.add((j, col))

        return len(found_indices)

    def pt1(self, input):
        self.debug(input)

        return self.GetRunicWords(input)

    def pt2(self, input):
        self.debug(input)

        return self.GetRunicSymbols(input)

    def pt3(self, input):
        self.debug(input)

        return self.GetRunicScales(input)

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
