# puzzle prompt: https://everybody.codes/event/2024/quests/15

import time
from collections import deque
from heapq import heappush, heappop
from functools import lru_cache
from itertools import count

from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2024
    _quest = 15

    _is_debugging = False

    DIRECTIONS = (1, -1, 1j, -1j)

    #complex numbers are good to parse maps
    def Parse(self, input):
        grid = {}
        start = None

        for y, line in enumerate(input):
            for x, char in enumerate(line):
                p = complex(x, y)
                
                if char in '#~':
                    continue

                grid[p] = char
                
                if y == 0 and char == '.':
                    start = p

        return grid, start

    def CollectHerbs(self, grid, start):
        target = frozenset(c for c in grid.values() if c.isalpha())

        collected = frozenset()
        if grid[start].isalpha():
            collected = frozenset([grid[start]])

        queue = deque([(start, collected, 0)])
        seen = {(start, collected)}

        while queue:
            pos, herbs, steps = queue.popleft()

            if pos == start and herbs == target:
                return steps

            for direction in self.DIRECTIONS:
                new_pos = pos + direction

                if new_pos not in grid:
                    continue

                char = grid[new_pos]
                new_herbs = herbs | {char} if char.isalpha() else herbs

                state = (new_pos, new_herbs)

                if state not in seen:
                    seen.add(state)
                    queue.append((new_pos, new_herbs, steps + 1))

        return -1

# solution.first: solved but took 25 minutes for part III
# solution.second: got me a morning, solved in 25 seconds but even I have trouble understanding what I did
# then when went to study my input for clues and then I saw, the herbs are compartimentalized with a passage in 
# the bottom:
#
#                               START
#                                 |
#                                 v
# +-------------------+ +-------------------+ +-------------------+
# |                   | |                   | |                   |
# |    LEFT REGION    | |   MIDDLE REGION   | |   RIGHT REGION    |
# |                   | |                   | |                   |
# |   A, B, C, D, E   | |   G, H, I, J, K   | |   N, O, P, Q, R   |
# |                   | |                   | |                   |
# |                   | |                   | |                   |
# |                   | |                   | |                   |
# |                   | |                   | |                   |
# |                   | |                   | |                   |
# |                   | |                   | |                   |
# |                 E <---> L           X <---> R                 |
# +-------------------+ +-------------------+ +-------------------+
#                     ^                     ^
#                  Passage 1             Passage 2
#
# and solves in less than a second!
    def CollectBigMap(self, input):
        grid, start = self.Parse(input)

        width = len(input[0])
        third = width // 3

        # Divide the map into three regions
        left = {
            p: c for p, c in grid.items()
            if p.real < third
        }

        middle = {
            p: c for p, c in grid.items()
            if third <= p.real < 2 * third
        }

        right = {
            p: c for p, c in grid.items()
            if p.real >= 2 * third
        }

        # Find the connections between the regions
        left_gate = next(p for p in left if p + 1 in middle)
        right_gate = next(p for p in right if p - 1 in middle)

        # Mark the passages as mandatory destinations
        middle[left_gate + 1] = "L"
        middle[right_gate - 1] = "X"

        # Solve each region independently
        left_steps = self.CollectHerbs(left, left_gate)
        middle_steps = self.CollectHerbs(middle, start)
        right_steps = self.CollectHerbs(right, right_gate)

        # Four additional steps for crossing the passages
        return left_steps + middle_steps + right_steps + 4

    def pt1(self, input):
        self.debug(input)

        grid, start = self.Parse(input)

        return self.CollectHerbs(grid, start)
    
    def pt2(self, input):
        self.debug(input)

        grid, start = self.Parse(input)
    
        return self.CollectHerbs(grid, start)
    
    def pt3(self, input):
        self.debug(input)
    
        return self.CollectBigMap(input)
    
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
