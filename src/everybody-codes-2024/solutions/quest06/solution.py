# puzzle prompt: https://everybody.codes/event/2024/quests/6

import time
import networkx as nx
from collections import Counter

from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2024
    _quest = 6

    _is_debugging = False

    def Parse(self, input):
        G = nx.DiGraph()

        fruit_id = 0

        for line in input:
            parent, children = line.split(":")

            for child in children.split(","):
                if child == "@":
                    child = f"@{fruit_id}"
                    fruit_id += 1

                G.add_edge(parent, child)

        return G

    def FindSingularity(self, input, part):
        G = self.Parse(input)

        if part == 3:
            G.remove_nodes_from(["BUG", "ANT"])

        # i could use nx.shortest_path in parts 1 and 2 but in part 3, since I remove the bugs and ants and it causes some fruits to detach from RR
        # nx.single_source_shortest_path only returns paths reachable from RR
        paths = {
                fruit: path
                for fruit, path in nx.single_source_shortest_path(G, "RR").items()
                if fruit.startswith("@")}

        depths = Counter(len(path) - 1 for path in paths.values())

        unique_paths = [
            path for path in paths.values()
            if depths[len(path) - 1] == 1
        ]

        if not unique_paths:
            return None

        path = max(unique_paths, key=len)

        if part == 1:
            return "".join(path[:-1]) + "@"
        else:
            return "".join(node[0] for node in path)

    def pt1(self, input):
        self.debug(input)

        return self.FindSingularity(input, 1)

    def pt2(self, input):
        self.debug(input)

        return self.FindSingularity(input, 2)

    def pt3(self, input):
        self.debug(input)

        return self.FindSingularity(input, 3)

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
