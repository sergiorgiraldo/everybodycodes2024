# puzzle prompt: https://everybody.codes/event/2024/quests/8

import time

from ..base.everybodycodes import *

class Solution(InputAsStringSolution):
    _year = 2024
    _quest = 8

    _is_debugging = False

    def BuildStonePyramid(self, input):
        total_blocks = 0

        # with every layer, (layer + 1) * 2 blocks are used
        for width  in range(1, input, 2): #width increases by 2 on each layer
            if total_blocks + width > input:
                return width * (total_blocks + width - input)

            total_blocks += width        

    def BuildMarblePyramid(self, input, test):
        priests = input

        #magic numbers from the puzzle
        if test:
            acolytes = 5
            blocks   = 50
        else:
            acolytes = 1_111
            blocks   = 20_240_000
            
        total_blocks = 1
        current_thickness = 1
        width = 1

        # while we haven't reached the number of blocks available
        while total_blocks < blocks:
            width += 2
            current_thickness = (current_thickness * priests) % acolytes
            total_blocks += current_thickness * width

        return width * (total_blocks - blocks)

    def BuildPlatinumPyramid(self, input, test):
        priests = input

        #magic numbers from the puzzle
        if test:
            acolytes = 5
            blocks   = 160
        else:
            acolytes = 10
            blocks   = 202_400_000

        heights = [1]
        thickness = 1
        total_blocks = 1
        width = 1

        # while we haven't reached the number of blocks available
        while total_blocks < blocks:
            thickness = ((thickness * priests) % acolytes) + acolytes

            width += 2

            heights = [0] + heights + [0]
            for i in range(len(heights)):
                heights[i] += thickness
            
            num_blocks = sum(heights)

            estimate_to_remove = priests * width
            for i in range(1, len(heights) - 1):
                removed_blocks = (estimate_to_remove * heights[i]) % acolytes
                num_blocks -= removed_blocks
            
            total_blocks = num_blocks

        return total_blocks - blocks

    def pt1(self, input):
        self.debug(input)

        return self.BuildStonePyramid(input)

    def pt2(self, input, test = False):
        self.debug(input)

        return self.BuildMarblePyramid(input, test)

    def pt3(self, input, test = False):
        self.debug(input)

        return self.BuildPlatinumPyramid(input, test)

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
