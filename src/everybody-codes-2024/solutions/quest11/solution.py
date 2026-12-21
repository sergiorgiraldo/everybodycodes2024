# puzzle prompt: https://everybody.codes/event/2024/quests/11

import time
from functools import cache

from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2024
    _quest = 11

    _is_debugging = False

    def Parse(self, input):
        conversion = dict()

        for line in input:
            termite, replacements = line.split(":")
            conversion[termite] = replacements.split(",")

        return conversion

    def CheckPopulations(self, input):
        conversion = self.Parse(input)
        
        max_termites = float("-inf")
        min_termites = float("inf")

        for state in conversion.keys():            
            population = self.CountTermites(conversion, state, 20)
            max_termites = max(max_termites, population) 
            min_termites = min(min_termites, population) 

        return max_termites - min_termites

    def CountTermites(self, input, initial, rounds):
        if isinstance(input, dict):
            conversion = input
        else:
            conversion = self.Parse(input)

        @cache
        def count(termite, rounds):
            if rounds == 0:
                return 1

            return sum(
                count(next_termite, rounds - 1)
                for next_termite in conversion[termite]
            )

        return count(initial, rounds)

    #used this for part I and II, then for part III, there are too many iterations
    # def CountTermites(self, input, initial, rounds):
    #     conversion = self.Parse(input)
    #
    #     state = [initial]
    #
    #     for _ in range (0,rounds):
    #         state = [termite for termites in state for termite in conversion[termites]]
    #    
    #    return state

    def pt1(self, input):
        self.debug(input)

        return self.CountTermites(input, "A", 4)

    def pt2(self, input):
        self.debug(input)

        return self.CountTermites(input, "Z", 10)

    def pt3(self, input):
        self.debug(input)

        return self.CheckPopulations(input)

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
