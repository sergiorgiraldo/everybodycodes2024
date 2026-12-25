# puzzle prompt: https://everybody.codes/event/2024/quests/20

import time
from collections import deque

from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2024
    _quest = 20

    _is_debugging = False

    def Parse(self, input):
        map = {
            complex(x, y): c
            for y, row in enumerate(input)
            for x, c in enumerate(row)
            if c != "#"
        }

        start = next(p for p, c in map.items() if c == "S")

        return map, start

    def GetHighestPoint(self, input):
        map, start = self.Parse(input)

        directions = (1, -1, 1j, -1j)

        delta = {
            ".": -1,
            "-": -2,
            "+": 1,
            "S": -1,
        }

        states = {(start, direction): 1000 for direction in directions} #initial altitude from the puzzle

        for _ in range(100): 
            new_state = {}

            for (position, direction), altitude in states.items():
                for candidate in (direction, direction * 1j, direction * -1j):
                    new_position = position + candidate

                    if new_position not in map:
                        continue

                    new_altitude = altitude + delta[map[new_position]]
                    key = (new_position, candidate)

                    new_state[key] = max(new_state.get(key, float("-inf")), new_altitude)

            states = new_state

        return max(states.values())

    def VisitCheckpoints(self, input):
        map, start = self.Parse(input)

        directions = (1, -1, 1j, -1j)

        delta = {
            ".": -1,
            "-": -2,
            "+": 1,
            "S": -1,
            "A": -1,
            "B": -1,
            "C": -1,
        }

        checkpoints = "ABC"

        states = {(start, direction, 0): 10000 for direction in directions} #initial altitude from the puzzle

        time = 0

        while states:
            time += 1
            new_state = {}

            for (position, direction, checkpoint), altitude in states.items():
                for candidate in (direction, direction * 1j, direction * -1j):
                    new_position = position + candidate

                    if new_position not in map:
                        continue

                    new_altitude = altitude + delta[map[new_position]]

                    new_checkpoint = checkpoint

                    if (checkpoint < 3 and 
                        map[new_position] == checkpoints[checkpoint]
                    ):
                        new_checkpoint += 1

                    #only check altitude restriction after reaching all checkpoints
                    if (
                        new_position == start and 
                        new_checkpoint == 3 and 
                        new_altitude >= 10000
                    ):
                        return time

                    key = (new_position, candidate, new_checkpoint)

                    new_state[key] = max(
                        new_state.get(key, float("-inf")),
                        new_altitude
                    )
                else:
                    continue

            else:
                states = new_state
                continue

    #brute-force            
    def GoSouth_bf(self, input):
        map, start = self.Parse(input)

        altitude = 384400

        height = max(int(p.imag) for p in map) + 1

        directions = (1, 1j, -1, -1j)

        loss = {
            ".": 1,
            "-": 2,
            "+": -1,
            "S": 1,
        }

        def tile(p):
            if p.imag < 0:
                return None

            wrapped = complex(p.real, p.imag % height)
            return map.get(wrapped)

        nodes = [
            (p, d)
            for p in map
            for d in directions
        ]

        index = {
            state: i
            for i, state in enumerate(nodes)
        }

        n = len(nodes)
        edges = [[] for _ in range(n)]

        for u, (p, d) in enumerate(nodes):
            for nd in (d, d * 1j, d * -1j):
                np = p + nd
                char = tile(np)

                if char is None:
                    continue

                wrapped = complex(np.real, np.imag % height)
                v = index[wrapped, nd]

                edges[u].append((
                    v,
                    loss[char],
                    int(nd.imag)
                ))

        # Calculate potentials to eliminate negative edge costs.
        potential = [0] * n

        for _ in range(n):
            changed = False

            for u in range(n):
                for v, cost, _ in edges[u]:
                    if potential[v] > potential[u] + cost:
                        potential[v] = potential[u] + cost
                        changed = True

            if not changed:
                break
        else:
            raise ValueError("Altitude-gaining cycle detected")

        # Separate zero-cost and positive-cost transitions.
        zero = [[] for _ in range(n)]
        positive = [[] for _ in range(n)]
        indegree = [0] * n
        largest_cost = 0

        for u in range(n):
            for v, cost, dy in edges[u]:
                adjusted = cost + potential[u] - potential[v]

                if adjusted == 0:
                    zero[u].append((v, dy))
                    indegree[v] += 1
                else:
                    positive[u].append((v, adjusted, dy))
                    largest_cost = max(largest_cost, adjusted)

        # Topological order for zero-cost transitions.
        queue = deque(
            u for u in range(n)
            if indegree[u] == 0
        )

        order = []

        while queue:
            u = queue.popleft()
            order.append(u)

            for v, _ in zero[u]:
                indegree[v] -= 1

                if indegree[v] == 0:
                    queue.append(v)

        if len(order) != n:
            raise ValueError(
                "Zero-cost cycle requires special handling"
            )

        # Initialize dynamic programming.
        starters = [
            index[start, d]
            for d in directions
        ]

        base = max(potential[u] for u in starters)
        absent = -10**18

        pending = {}

        for u in starters:
            t = base - potential[u]
            pending.setdefault(t, [absent] * n)[u] = 0

        seen = {}
        t = 0
        best = -1
        skipped = False

        margin = (
            max(potential)
            - min(potential)
            + 3 * largest_cost
            + 5
        )

        while pending:

            # Detect repeating DP states and skip cycles.
            if not skipped and t < altitude - margin:

                window = [
                    pending.get(i)
                    for i in range(t, t + largest_cost + 1)
                ]

                top = max(
                    (
                        max(a)
                        for a in window
                        if a is not None
                    ),
                    default=absent
                )

                if top != absent:
                    signature = tuple(
                        tuple(
                            y - top if y != absent else absent
                            for y in a
                        )
                        if a is not None else ()
                        for a in window
                    )

                    if signature in seen:
                        old_t, old_top = seen[signature]

                        period = t - old_t
                        south_shift = top - old_top

                        if (
                            period > 0
                            and south_shift >= 0
                            and south_shift % height == 0
                        ):
                            repeats = (
                                altitude - margin - t
                            ) // period

                            if repeats > 0:
                                pending = {
                                    k + repeats * period: [
                                        y + repeats * south_shift
                                        if y != absent else absent
                                        for y in values
                                    ]
                                    for k, values in pending.items()
            }

                                t += repeats * period
                                skipped = True
                                continue

                    else:
                        seen[signature] = (t, top)

            current = pending.pop(t, None)

            if current is not None:

                # Process zero-cost transitions.
                for u in order:
                    y = current[u]

                    if y == absent:
                        continue

                    spent = t - base + potential[u]

                    if spent == altitude:
                        best = max(best, y)
                        continue

                    if spent > altitude:
                        continue

                    for v, dy in zero[u]:
                        yy = y + dy

                        if (
                            yy >= 0
                            and t - base + potential[v] <= altitude
                        ):
                            current[v] = max(current[v], yy)

                # Process positive-cost transitions.
                for u, y in enumerate(current):
                    if y == absent:
                        continue

                    if t - base + potential[u] >= altitude:
                        continue

                    for v, cost, dy in positive[u]:
                        yy = y + dy
                        nt = t + cost

                        if (
                            yy < 0
                            or nt - base + potential[v] > altitude
                        ):
                            continue

                        target = pending.setdefault(
                            nt, [absent] * n
                        )

                        target[v] = max(target[v], yy)

            t += 1

        return best if best >= 0 else None

    # if you check the input, the best route is highlighted, 2 steps to right (*)
    # then all the way down (O), this (O) repeats until I land
    '''
    #...........................S**O..............................#
    #......+.......#.......-...-...O...-.#.#.#.#.........#.+...-..#
    ##.....................#.......O.............#.......#........#
    #............#.#...........#.-.O.-.....#.-.....#...#..........#
    #..............................O..............................#
    #..-.#.+.......#.#.#...-.#.#...O.#.........-...........+......#
    #...#.........#.#............##O....#..............#..#.......#
    #....-.....#.....#...#...#.....O.....#...-.........#.....-.#.-#
    #..............................O..............................#
    ##.-...+...#.......-.......-...O...-...............-...+...-..#
    #..#...............#.....#.....O.#............................#
    #-...-...-...#...-.......#.....O.........-.......-...-........#
    '''
    #
    #for the test input, it is more convoluted, I avoid a minus and get a plus while reaching the right column
    '''
    #......S...O..#  
    #-...+.*.-.O.+#
    #......**..O..#
    #..+...-*..O..#
    #.......**.O..#
    #-...-...*.O.-#
    #........**O..#
    #..#...+...O..#    
    '''
    def GoSouth(self, input, real_input=False):
        map, start = self.Parse(input)
        altitude = 384400
        height = max(int(p.imag) for p in map) + 1

        changes = {
            ".": -1,
            "-": -2,
            "+": 1,
            "S": -1,
        }

        position = start

        if real_input:
            initial_moves = [
                1,   # Right
                1,   # Right
                1.   # Right
            ]
        else:
            initial_moves = [
                1j,  # Down
                1j,  # Down
                1,   # Right
                1j,  # Down
                1j,  # Down
                1,   # Right
                1j,  # Down
                1j,  # Down
                1,   # Right
                1,   # Right
            ]

        for move in initial_moves:
            position += move
            wrapped = complex(position.real, position.imag % height)
            altitude += changes[map[wrapped]]

        while altitude > 0:
            position += 1j

            wrapped = complex(position.real, position.imag % height)

            altitude += changes[map[wrapped]]

        return int(position.imag)

    def pt1(self, input):
        self.debug(input)

        return self.GetHighestPoint(input)

    def pt2(self, input):
        self.debug(input)

        return self.VisitCheckpoints(input)

    def pt3(self, input, real_input):
        self.debug(input)

        return self.GoSouth(input, real_input)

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

        res = self.pt3(self.input, True)

        end_time = time.time()

        self.solve("3", res, (end_time - start_time))


if __name__ == "__main__":
    solution = Solution(1)
    solution.part_1()

    solution = Solution(2)
    solution.part_2()

    solution = Solution(3)
    solution.part_3()
