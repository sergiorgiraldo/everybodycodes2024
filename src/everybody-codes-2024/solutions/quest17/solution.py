# puzzle prompt: https://everybody.codes/event/2024/quests/17

import time
from itertools import combinations
from math import prod

import networkx as nx

from ..base.everybodycodes import *


class Solution(InputAsLinesSolution):
    _year = 2024
    _quest = 17

    _is_debugging = False

    def Parse(self, input):
        height = len(input)

        return [
            (x, height - y)
            for y, line in enumerate(input)
            for x, char in enumerate(line, start=1)
            if char == "*"
        ]

    # graphs and trees are networkx specialty
    def BuildConstellation(self, input, brilliant=False):
        stars = self.Parse(input)

        G = nx.Graph()
        G.add_nodes_from(stars)

        for (x1, y1), (x2, y2) in combinations(stars, 2):
            distance = abs(x1 - x2) + abs(y1 - y2)  # manhattan distance

            if brilliant and distance >= 6:  # magic number from the puzzle
                continue

            G.add_edge((x1, y1), (x2, y2), weight=distance)

        if brilliant:
            sizes = []

            for component in nx.connected_components(G):
                subgraph = G.subgraph(component)
                tree = nx.minimum_spanning_tree(subgraph)

                size = len(component) + tree.size(weight="weight")
                sizes.append(size)

            return int(
                prod(sorted(sizes, reverse=True)[:3])
            )  # magic number from the puzzle
        else:
            tree = nx.minimum_spanning_tree(G)

            return len(stars) + int(tree.size(weight="weight"))

    def pt1(self, input):
        self.debug(input)

        return self.BuildConstellation(input)

    def pt2(self, input):
        self.debug(input)

        return self.BuildConstellation(input)

    def pt3(self, input):
        self.debug(input)

        return self.BuildConstellation(input, True)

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
