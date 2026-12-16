# puzzle prompt: https://everybody.codes/event/2024/quests/1

import time
from collections import Counter
import re

from ..base.everybodycodes import *

class Solution(InputAsStringSolution):
    _year = 2026
    _quest = 1

    _is_debugging = False

    def FightSingles(self, input):
        creatures = Counter(input)

        return creatures["B"] + 3 * creatures["C"] 

    def FightPairs(self, input):
        #ord('A') is 65 single 0 pair 1
        #ord('B') is 66 single 1 pair 2
        #ord('C') is 67 single 3 pair 4
        #ord('D') is 68 single 5 pair 6
        def potions(n, single):
            return max(0, 2 * (n - 65) - 1) + (not single)

        res = 0
        for pair in re.findall(r"[A-Xa-x]{2}", input):
            first, second = pair

            if first != "x" and second != "x":
                res += potions(ord(first), False)
                res += potions(ord(second), False)    
            elif first == "x" and second != "x":
                res += potions(ord(second), True) 
            elif second == "x" and first != "x":
                res += potions(ord(first), True) 

        return res

    def FightTriples(self, input):
        # ord('A') is 65: single 0, pair 1, triple 2
        # ord('B') is 66: single 1, pair 2, triple 3
        # ord('C') is 67: single 3, pair 4, triple 5
        # ord('D') is 68: single 5, pair 6, triple 7

        def potions(n, bonus):
            return max(0, 2 * (n - 65) - 1) + bonus

        res = 0

        for triple in re.findall(r"[A-Xa-x]{3}", input):
            creatures = [c for c in triple if c != "x"]
            bonus = max(0, len(creatures) - 1)

            for creature in creatures:
                res += potions(ord(creature), bonus)

        return res

    def pt1(self, input):
        self.debug(input)

        res = self.FightSingles(input)

        return res

    def pt2(self, input):
        self.debug(input)

        res = self.FightPairs(input)

        return res

    def pt3(self, input):
        self.debug(input)

        res = self.FightTriples(input)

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

        self.solve("2", res, (end_time - start_time), False)

    def part_3(self):
        start_time = time.time()

        res = self.pt3(self.input)

        end_time = time.time()

        self.solve("3", res, (end_time - start_time), False)


if __name__ == "__main__":
    solution = Solution(1)
    solution.part_1()

    solution = Solution(2)
    solution.part_2()

    solution = Solution(3)
    solution.part_3()
