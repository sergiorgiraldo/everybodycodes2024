import time
from collections import deque

from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2024
    _quest = 15
    _is_debugging = False

    DIRECTIONS = (1, -1, 1j, -1j)

    def Parse(self, input):
        grid = {}
        start = None
        herbs = set()

        for y, line in enumerate(input):
            for x, char in enumerate(line):
                pos = complex(x, y)

                if char in "#~":
                    continue

                grid[pos] = char

                if y == 0 and char == ".":
                    start = pos

                if char.isupper():
                    herbs.add(char)

        return grid, start, herbs

    def CollectHerbs(self, grid, start, herbs):
        if start is None or start not in grid:
            return -1

        herb_bits = {
            herb: 1 << i
            for i, herb in enumerate(sorted(herbs))
        }

        target = (1 << len(herbs)) - 1
        initial = herb_bits.get(grid[start], 0)

        queue = deque([(start, initial, 0)])
        visited = {(start, initial)}

        while queue:
            pos, collected, steps = queue.popleft()

            if pos == start and collected == target:
                return steps

            for direction in self.DIRECTIONS:
                neighbor = pos + direction

                if neighbor not in grid:
                    continue

                new_collected = (
                    collected | herb_bits.get(grid[neighbor], 0)
                )

                state = (neighbor, new_collected)

                if state in visited:
                    continue

                visited.add(state)
                queue.append((neighbor, new_collected, steps + 1))

        return -1

    def pt1(self, input):
        self.debug(input)

        grid, start, herbs = self.Parse(input)

        return self.CollectHerbs(grid, start, herbs)
    
    def pt2(self, input):
        self.debug(input)

        grid, start, herbs = self.Parse(input)
    
        return self.CollectHerbs(grid, start, herbs)    
    
    def pt3(self, input):
        self.debug(input)

        grid, start, herbs = self.Parse(input)
    
        return self.CollectHerbs(grid, start, herbs)    
    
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
