# puzzle prompt: https://everybody.codes/event/2024/quests/14

import time
from collections import deque

from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2024
    _quest = 14

    _is_debugging = False

    directions = {
        "U": (0, 1, 0),
        "D": (0, -1, 0),
        "R": (1, 0, 0),
        "L": (-1, 0, 0),
        "F": (0, 0, 1),
        "B": (0, 0, -1)
    }

    def Parse(self, input):
        steps = []

        for line in input:
            steps.append([(step[0], int(step[1:])) for step in line.split(",")])

        return steps

    def GetHeight(self, steps):
        position = (0, 0, 0)
        max_height = 0

        for direction, segments in steps:
            delta = self.directions[direction]

            position = tuple(
                p + d * segments
                for p, d in zip(position, delta)
            )

            max_height = max(max_height, position[1])

        return max_height

    def FillBranches(self, steps, seen):
        position = (0, 0, 0)

        for direction, segments in steps:
            delta = self.directions[direction]

            for _ in range(segments):
                position = tuple(
                    p + d
                    for p, d in zip(position, delta)
                )

                seen.add(position)

        return position #this is only needed for part III

    def GetUmbrelaTree(self, input):
        plans = self.Parse(input)
        
        seen = set()

        for steps in plans:
            self.FillBranches(steps, seen)

        return len(seen)

    #bfs
    def FindDistancetoTrunk(self, start, seen):
        queue = deque([(start, 0)])
        distances = {start: 0}

        while queue:
            position, distance = queue.popleft()

            for delta in self.directions.values():
                neighbor = tuple(
                    p + d
                    for p, d in zip(position, delta)
                )

                if neighbor in seen and neighbor not in distances:
                    distances[neighbor] = distance + 1
                    queue.append((neighbor, distance + 1))

        return distances

    def GetMinimumMurkiness(self, input):
        plans = self.Parse(input)

        seen = {(0, 0, 0)}
        leaves = []

        for steps in plans:
            leaf = self.FillBranches(steps, seen)
            leaves.append(leaf)

        trunk = {
            position
            for position in seen
            if position[0] == 0 and position[2] == 0 and position[1] > 0
        }

        total_distances = {position: 0 for position in trunk}

        for leaf in leaves:
            distances = self.FindDistancetoTrunk(leaf, seen)

            for position in trunk:
                if position in distances:
                    total_distances[position] += distances[position]
                else:
                    total_distances[position] = float("inf")

        return min(total_distances.values())

    def pt1(self, input):
        self.debug(input)

        steps = self.Parse(input)[0] #there is only one plan

        return self.GetHeight(steps)

    def pt2(self, input):
        self.debug(input)

        return self.GetUmbrelaTree(input)

    def pt3(self, input):
        self.debug(input)

        return self.GetMinimumMurkiness(input)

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
