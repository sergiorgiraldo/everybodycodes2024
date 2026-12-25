# puzzle prompt: https://everybody.codes/event/2024/quests/15

import time
from collections import deque
from functools import lru_cache
from heapq import heappop, heappush
from itertools import count

from ..base.everybodycodes import *


class Solution(InputAsLinesSolution):
    _year = 2024
    _quest = 15

    _is_debugging = False

    DIRECTIONS = (1, -1, 1j, -1j)

    # complex numbers are good to parse maps
    def Parse(self, input):
        grid = {}
        start = None
        herbs = set()
        for y, line in enumerate(input):
            for x, char in enumerate(line):
                p = complex(x, y)

                if char in "#~":
                    continue

                grid[p] = char

                if y == 0 and char == ".":
                    start = p
                if char.isalpha():
                    herbs.add(char)

        return grid, start, sorted(herbs)

    # I had to rewrite from scratch, look solution.first. It works pretty well for part 1 and 2, takes 25 minutes for part 3,
    # well, still takes 25 seconds but i couldnt get bettter
    # - A* instead of BFS: Explores states according to their estimated total route length, rather than simply their distance from the entrance.
    # - Minimum spanning tree heuristic: Estimates the remaining distance needed to connect uncollected herb types and the entrance.
    # - Precomputed distances: I run BFS once per herb type to calculate distances used by the heuristic
    # - Integer annd Bitmasks: converts positions to integer indices for faster searches
    # - Heuristic: never overestimates the necessary remaining distance, so A* returns the exact shortest route, not an approximation.
    def Solve(self, text):
        grid, start, herbs = self.Parse(text)

        if start not in grid:
            return -1
        k = len(herbs)
        bits = {h: 1 << i for i, h in enumerate(herbs)}
        target = (1 << k) - 1
        cells = list(grid)
        index = {p: i for i, p in enumerate(cells)}
        neighbors = [
            [index[q] for d in self.DIRECTIONS if (q := p + d) in index] for p in cells
        ]
        labels = [bits.get(grid[p], 0) for p in cells]
        start_id = index[start]
        n = len(cells)

        def distances(sources):
            dist = [-1] * n
            q = deque()
            for s in sources:
                dist[s] = 0
                q.append(s)
            while q:
                p = q.popleft()
                for v in neighbors[p]:
                    if dist[v] < 0:
                        dist[v] = dist[p] + 1
                        q.append(v)
            return dist

        dist = [distances([start_id])]
        for bit in [1 << i for i in range(k)]:
            dist.append(distances([i for i, b in enumerate(labels) if b == bit]))

        # Metric lower bounds between the entrance and herb types.
        metric = [[0] * (k + 1) for _ in range(k + 1)]
        for a in range(k + 1):
            for b in range(a + 1, k + 1):
                candidates = [
                    dist[a][i]
                    for i, lab in enumerate(labels)
                    if (i == start_id if b == 0 else lab == (1 << (b - 1)))
                ]
                value = min((d for d in candidates if d >= 0), default=10**9)
                metric[a][b] = metric[b][a] = value

        # minimum spanning tree heuristic
        @lru_cache(maxsize=None)
        def mst(remaining):
            nodes = [0] + [i + 1 for i in range(k) if remaining & (1 << i)]
            if len(nodes) == 1:
                return 0
            used = {nodes[0]}
            best = {v: metric[0][v] for v in nodes[1:]}
            total = 0
            while best:
                v = min(best, key=best.get)
                total += best.pop(v)
                used.add(v)
                for w in best:
                    if metric[v][w] < best[w]:
                        best[w] = metric[v][w]
            return total

        def heuristic(p, mask):
            remaining = target ^ mask
            if not remaining:
                return dist[0][p]
            connection = min(dist[i + 1][p] for i in range(k) if remaining & (1 << i))
            return connection + mst(remaining)

        initial = labels[start_id]
        best = {(start_id, initial): 0}
        serial = count()
        heap = [(heuristic(start_id, initial), 0, next(serial), start_id, initial)]
        expanded = 0
        while heap:
            _, g, _, p, mask = heappop(heap)

            if best.get((p, mask)) != g:
                continue

            expanded += 1
            if p == start_id and mask == target:
                return g

            for v in neighbors[p]:
                newmask = mask | labels[v]
                state = (v, newmask)
                ng = g + 1
                if ng < best.get(state, 10**12):
                    best[state] = ng
                    heappush(
                        heap, (ng + heuristic(v, newmask), ng, next(serial), v, newmask)
                    )
        return -1

    def pt1(self, input):
        self.debug(input)

        return self.Solve(input)

    def pt2(self, input):
        self.debug(input)

        return self.Solve(input)

    def pt3(self, input):
        self.debug(input)

        return self.Solve(input)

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
