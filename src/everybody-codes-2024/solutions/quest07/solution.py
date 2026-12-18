# puzzle prompt: https://everybody.codes/event/2024/quests/7

import time
from itertools import combinations
from bisect import bisect_right

from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2024
    _quest = 7

    _is_debugging = False

    operations = {
        "+": lambda v: v + 1,
        "-": lambda v: v - 1,
        "=": lambda v: v
    }

    def Parse(self, input, size):

        chariots = {}

        for line in input:
            chariot, plans = line.split(":")
            plans = plans.split(",")

            repetitions = (size + len(plans) - 1) // len(plans)

            chariots[chariot] = [self.operations[plan] for plan in (plans * repetitions)[:size]]

        return chariots

    def ParseTrack(self, track):
        top = track[0][1:]
        right = "".join(row[-1] for row in track[1:])
        bottom = track[-1][-2::-1]
        left = "".join(row[0] for row in track[-2:0:-1])

        return top + right + bottom + left + "S"

    def ParseComplexTrack(self, track):
        directions = [
            (0, 1),    # right
            (1, 0),    # down
            (0, -1),   # left
            (-1, 0)    # up
        ]

        cells = {
            (r, c): char
            for r, row in enumerate(track)
            for c, char in enumerate(row)
            if char != " "
        }

        start = next(pos for pos, char in cells.items() if char == "S")

        position = start
        direction = 0
        visited = {start}
        result = []

        while True:
            # Prefer straight, then right, then left
            for turn in (0, 1, -1):
                new_direction = (direction + turn) % 4
                dr, dc = directions[new_direction]

                next_position = (
                    position[0] + dr,
                    position[1] + dc
                )

                if next_position == start and len(visited) == len(cells):
                    result.append("S")
                    return "".join(result)

                if next_position in cells and next_position not in visited:
                    position = next_position
                    direction = new_direction

                    visited.add(position)
                    result.append(cells[position])
                    break
            else:
                raise ValueError("Could not complete the track")

    def GeneratePlans(self):
        positions = range(11)

        for plus in combinations(positions, 5):
            remaining = [i for i in positions if i not in plus]

            for minus in combinations(remaining, 3):
                plan = ["="] * 11

                for i in plus:
                    plan[i] = "+"

                for i in minus:
                    plan[i] = "-"

                yield "".join(plan)

    def SimulateChariots(self, input):
        chariots = self.Parse(input, 10)
        
        accum = {}
        
        for chariot, plans in chariots.items():
            current = 10
            
            accum[chariot] = 0

            for plan in plans:
                current = plan(current)
                accum[chariot] += current

        sorted_chariots = sorted(accum, key=accum.get, reverse=True)

        return "".join(sorted_chariots)

    def RaceKnights(self, input, map):
        track = self.ParseTrack(map)
        chariots = self.Parse(input, len(track) * 10)

        accum = {}
        
        for chariot, plans in chariots.items():
            current = 10
            
            accum[chariot] = 0

            for position, terrain in enumerate(track * 10):
                if terrain == "=" or terrain == "S":
                    current = plans[position](current)
                else:
                    current = self.operations[terrain](current)

                current = max(0, current) #power cannot be less than zero
                accum[chariot] += current

        sorted_chariots = sorted(accum, key=accum.get, reverse=True)

        return "".join(sorted_chariots)

    # def CalculateEssence(self, plan, track, loops):
    #     changes = {
    #         "+": 1,
    #         "-": -1,
    #         "=": 0
    #     }
    #
    #     current = 10
    #     accum = 0
    #
    #     for position, terrain in enumerate(track * loops):
    #         action = plan[position % len(plan)]
    #
    #         if terrain not in ("=", "S"):
    #             action = terrain
    #
    #         current = max(0, current + changes[action])
    #         accum += current
    #
    #     return accum

    # This qass a straightforward implementation, but it halted my mac :) For every one of the 9240 plans (11!/(5!3!3!)), I simulate 2024 complete loops.
    # If my track contains 300 segments, that means approximately 5.6 billions iterations
    # To optimize, i know each plan contains 11 actions. After 11 complete laps, both the track and the action plan return to their starting positions.
    # Therefore, we can calculate a block of 11 laps once, then apply its effects 184 times (2024 // 11)
    def CalculateEssence(self, plan, track, loops):
        changes = {
            "+": 1,
            "-": -1,
            "=": 0
        }

        block_loops = min(len(plan), loops)

        while loops % block_loops != 0:
            block_loops -= 1

        repetitions = loops // block_loops

        block = track * block_loops

        prefix = 0
        minimum = 0
        prefix_sum = 0

        thresholds = []
        threshold_sum = [0]

        for position, terrain in enumerate(block):
            action = plan[position % len(plan)]

            if terrain not in ("=", "S"):
                action = terrain

            prefix += changes[action]
            minimum = min(minimum, prefix)

            prefix_sum += prefix

            threshold = -minimum
            thresholds.append(threshold)
            threshold_sum.append(threshold_sum[-1] + threshold)

        current = 10
        accum = 0
        size = len(block)

        for _ in range(repetitions):
            index = bisect_right(thresholds, current)

            count = size - index

            correction = (
                threshold_sum[-1]
                - threshold_sum[index]
                - count * current
            )

            accum += size * current + prefix_sum + correction

            current = max(
                current + prefix,
                threshold + prefix
            )

        return accum

    def RaceDuel(self, input, map):
        track = self.ParseComplexTrack(map)

        rival = input[0].split(":")[1].replace(",", "")

        rival_essence = self.CalculateEssence(rival, track, 2024)

        victories = 0

        for plan in self.GeneratePlans():
            essence = self.CalculateEssence(plan, track, 2024)

            if essence > rival_essence:
                victories += 1

        return victories

    def pt1(self, input):
        self.debug(input)

        return self.SimulateChariots(input)

    def pt2(self, input, map):
        self.debug(input)

        return self.RaceKnights(input, map)

    def pt3(self, input, map):
        self.debug(input)

        return self.RaceDuel(input, map)

    def part_1(self):
        start_time = time.time()

        res = self.pt1(self.input)

        end_time = time.time()

        self.solve("1", res, (end_time - start_time))

    def part_2(self):
        start_time = time.time()

        map = [
                "S-=++=-==++=++=-=+=-=+=+=--=-=++=-==++=-+=-=+=-=+=+=++=-+==++=++=-=-=--",
                "-                                                                     -",
                "=                                                                     =",
                "+                                                                     +",
                "=                                                                     +",
                "+                                                                     =",
                "=                                                                     =",
                "-                                                                     -",
                "--==++++==+=+++-=+=-=+=-+-=+-=+-=+=-=+=--=+++=++=+++==++==--=+=++==+++-"
                ]

        res = self.pt2(self.input, map)

        end_time = time.time()

        self.solve("2", res, (end_time - start_time))

    def part_3(self):
        start_time = time.time()

        map = [
                "S+= +=-== +=++=     =+=+=--=    =-= ++=     +=-  =+=++=-+==+ =++=-=-=--",
                "- + +   + =   =     =      =   == = - -     - =  =         =-=        -",
                "= + + +-- =-= ==-==-= --++ +  == == = +     - =  =    ==++=    =++=-=++",
                "+ + + =     +         =  + + == == ++ =     = =  ==   =   = =++=",
                "= = + + +== +==     =++ == =+=  =  +  +==-=++ =   =++ --= + =",
                "+ ==- = + =   = =+= =   =       ++--          +     =   = = =--= ==++==",
                "=     ==- ==+-- = = = ++= +=--      ==+ ==--= +--+=-= ==- ==   =+=    =",
                "-               = = = =   +  +  ==+ = = +   =        ++    =          -",
                "-               = + + =   +  -  = + = = +   =        +     =          -",
                "--==++++==+=+++-= =-= =-+-=  =+-= =-= =--   +=++=+++==     -=+=++==+++-"
                ]

        res = self.pt3(self.input, map)

        end_time = time.time()

        self.solve("3", res, (end_time - start_time))


if __name__ == "__main__":
    solution = Solution(1)
    solution.part_1()

    solution = Solution(2)
    solution.part_2()

    solution = Solution(3)
    solution.part_3()
