# puzzle prompt: https://everybody.codes/event/2024/quests/12

import time

from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2024
    _quest = 12

    _is_debugging = False

    def Parse(self, input):
        launchers = {}
        targets = []

        rows = [
            line
            for line in input
            if not line.startswith("=")
        ]

        for y, row in enumerate(rows[::-1]):
            for x, char in enumerate(row):
                if char in "ABC":
                    launchers[char] = (x, y)
                elif char == "T":
                    targets.append((x, y))

        return launchers, targets

# The projectile travels in three stages:
#
# Diagonally upward for P steps.
# Horizontally for P steps.
# Diagonally downward until it reaches the ground (P + height difference).
#
# For a projectile launched from (Xl, Yl), the descending trajectory to reach (Xt, Yt) satisfies:
#
# Xt = Xl + 3P + Yl - Yt => P = (Xt - Xl - Yl + Yt) / 3
# This must be an integer division greater than zero
    def GetPower(self, launcher, target):
        xl, yl = launcher
        xt, yt = target

        numerator = xt - xl - yl + yt

        if numerator % 3 != 0:
            return None

        power = numerator // 3

        if power <= 0:
            return None

        # Target must be on the descending trajectory
        if xt < xl + 2 * power:
            return None

        return power

    def FindBestShots(self, input):
        launchers, targets = self.Parse(input)

        targets.sort(key=lambda target: (-target[1], target[0]))

        total = 0

        for target in targets:
            possible_shots = []

            for segment, position in launchers.items():
                power = self.GetPower(position, target)

                if power is not None:
                    ranking = ("ABC".index(segment) + 1) * power
                    possible_shots.append((ranking, segment, power))

            if not possible_shots:
                raise ValueError(f"No valid shot for target {target}")

            # Choose the shot with the lowest ranking
            ranking, segment, power = min(possible_shots)

            total += ranking

        return total
    
    def pt1(self, input):
        self.debug(input)

        return self.FindBestShots(input)

    def pt2(self, input):
        self.debug(input)

        res = 0

        return res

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

        self.solve("3", res, (end_time - start_time))


if __name__ == "__main__":
    solution = Solution(1)
    solution.part_1()

    #solution = Solution(2)
    #solution.part_2()

    #solution = Solution(3)
    #solution.part_3()
