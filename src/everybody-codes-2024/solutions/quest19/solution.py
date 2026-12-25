# puzzle prompt: https://everybody.codes/event/2024/quests/19

import time

from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2024
    _quest = 19

    _is_debugging = False

    def Parse(self, input, optimize = False):
        key = input[0]

        lines = input[2:]
        height = len(lines)
        width = len(lines[0])

        if optimize: 
            # Each position initially contains its own index
            grid = {
                complex(x, y): y * width + x
                for y in range(height)
                for x in range(width)
            }
        else:
            grid = {
                complex(x, y): char
                for y, line in enumerate(lines)
                for x, char in enumerate(line)
            }

        return grid, height, width, key

    def Decode(self, input, rounds = 1):
        grid, height, width, key = self.Parse(input)

        seen = {}
        round_number = 0

        while round_number < rounds:
            state = "".join(
                grid[complex(x, y)]
                for y in range(height)
                for x in range(width)
            )

            if state in seen:
                cycle_length = round_number - seen[state]
                remaining = rounds - round_number

                round_number += (remaining // cycle_length) * cycle_length

                if round_number == rounds:
                    break
            else:
                seen[state] = round_number

            self.RotateGrid(grid, height, width, key)

            round_number += 1

        decoded = "".join(
            grid[complex(x, y)]
            for y in range(height)
            for x in range(width)
        )

        start = decoded.index(">")
        end = decoded.index("<")
        assert start < end and start // width == end // width, "invalid decoding"

        return decoded[start + 1:end]

    # i thought memoization would be enough but it ran for 10 minutes w/out returning :) 
    # so chnaged for this version where i take advantage from the fact that rotations only move the chars
    # chars are never changed. i calculate where each character moves after one round and 
    # then apply that permutation 1048576000 times
    def DecodeOptimized(self, input):
        grid, height, width, key = self.Parse(input, True)

        rounds = 1048576000 #magic number from the puzzle

        # Apply one round to discover the permutation
        self.RotateGrid(grid, height, width, key)

        # permutation[destination] = source
        permutation = [
            grid[complex(x, y)]
            for y in range(height)
            for x in range(width)
        ]

        # Original characters
        original = "".join(input[2:])

        size = width * height

        # Apply permutation cycles
        result = [""] * size
        visited = set()

        for start in range(size):
            if start in visited:
                continue

            cycle = []
            position = start

            while position not in visited:
                visited.add(position)
                cycle.append(position)
                position = permutation[position]

            length = len(cycle)
            shift = rounds % length

            for i, destination in enumerate(cycle):
                source = cycle[(i + shift) % length]
                result[destination] = original[source]

        decoded = "".join(result)

        start = decoded.index(">")
        end = decoded.index("<")
        assert start < end and start // width == end // width, "Invalid decoding"

        return decoded[start + 1:end]

    def RotateGrid(self, grid, height, width, key):
        # Clockwise order, starting at top-left
        offsets = [-1-1j, -1j, 1-1j, 1, 1+1j, 1j, -1+1j, -1]

        # Only interior cells are rotation points
        for y in range(1, height - 1):
            for x in range(1, width - 1):
                center = complex(x, y)

                # Repeat the key as necessary
                direction = key[((y - 1) * (width - 2) + (x - 1)) % len(key)]

                positions = [center + offset for offset in offsets]
                chars = [grid[pos] for pos in positions]

                if direction == "R":
                    chars = chars[-1:] + chars[:-1]
                else:
                    chars = chars[1:] + chars[:1]

                for pos, char in zip(positions, chars):
                    grid[pos] = char

    def pt1(self, input):
        self.debug(input)

        return self.Decode(input)

    def pt2(self, input):
        self.debug(input)

        return self.Decode(input, 100)

    def pt3(self, input):
        self.debug(input)

        return self.DecodeOptimized(input)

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
