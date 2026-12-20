# puzzle prompt: https://everybody.codes/event/2024/quests/10

import time

from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2024
    _quest = 10

    _is_debugging = False

    def Parse(self, input):
        return [list(line) for line in input]

    #8 X 8 grids
    def ParseStack(self, input):
        grids = []
        for i in range(0, len(input), 9):
            for j in range(0, len(input[i]), 9):
                grids.append([list(line[j:j + 8]) for line in input[i:i + 8]])

        return grids

    #.   01234567
    #  0 **PCBS**
    #  1 **RLNW**
    #  2 BV....PT
    #  3 CR....HZ
    #  4 FL....JW
    #  5 SG....MN
    #  6 **FTZV**
    #  7 **GMJH**
    #  find the symbols in the position marked with .
    def GetRunicWord(self, input):
        grid = self.Parse(input)

        return self.FillGrid(grid)

    def FillGrid(self, grid):
        runic = []

        for row in range(2, 6):
            for col in range(2, 6):
                symbols_row = [grid[row][0], grid[row][1], grid[row][6], grid[row][7]]
                symbols_col = [grid[0][col], grid[1][col], grid[6][col], grid[7][col]]

                for symbol in symbols_row:
                    if symbol in symbols_col:
                        runic.append(symbol)
                        break
        
        return "".join(runic)

    #ord("A") is 65 power 1, ord("B") is 66 power 2, ...
    def GetRunicPower(self, runic):
        total = 0
        
        for position, char in enumerate(runic):
            total += (position + 1) * (ord(char) - 64)
        
        return total

    def GetTotalRunicPower(self, input):
        total = 0

        grids = self.ParseStack(input)

        for grid in grids:
            runic = self.FillGrid(grid)
            total += self.GetRunicPower(runic)

        return total

    def FillWall(self, wall, start_row, start_col):
        changed = False

        # Fill the central 4x4 grid
        for row in range(2, 6):
            for col in range(2, 6):

                r = start_row + row
                c = start_col + col

                if wall[r][c] != ".":
                    continue

                symbols_row = {
                    wall[r][start_col + i]
                    for i in [0, 1, 6, 7]
                } - {"?"}

                symbols_col = {
                    wall[start_row + i][c]
                    for i in [0, 1, 6, 7]
                } - {"?"}

                used = {
                    wall[start_row + i][start_col + j]
                    for i in range(2, 6)
                    for j in range(2, 6)
                } - {"."}

                # Find matching symbols
                candidates = (symbols_row & symbols_col) - used

                # Handle unknown symbols
                if not candidates and len(symbols_row) < 4 and len(symbols_col) == 4:
                    candidates = symbols_col - used
                if not candidates and len(symbols_col) < 4 and len(symbols_row) == 4:
                    candidates = symbols_row - used

                if len(candidates) == 1:
                    wall[r][c] = candidates.pop()
                    changed = True

        # Resolve unknown symbols using completed rows and columns
        for is_row in [True, False]:
            for i in range(2, 6):

                if is_row:
                    inner = [
                        (start_row + i, start_col + k)
                        for k in range(2, 6)
                    ]

                    outer = [
                        (start_row + i, start_col + k)
                        for k in [0, 1, 6, 7]
                    ]
                else: #is_column
                    inner = [
                        (start_row + k, start_col + i)
                        for k in range(2, 6)
                    ]

                    outer = [
                        (start_row + k, start_col + i)
                        for k in [0, 1, 6, 7]
                    ]

                for target, other, missing in [
                    (inner, outer, "."),
                    (outer, inner, "?")]:
                    target_symbols = [wall[r][c] for r, c in target]
                    other_symbols = [wall[r][c] for r, c in other]

                    if (target_symbols.count(missing) == 1
                        and all(x not in ".?" for x in other_symbols)):
                        difference = set(other_symbols) - set(target_symbols)

                        if len(difference) == 1:
                            index = target_symbols.index(missing)
                            r, c = target[index]

                            wall[r][c] = difference.pop()
                            changed = True

        return changed

    def BuildShrine(self, input):
        self.debug(input)

        wall = self.Parse(input)
        height = len(wall)
        width = len(wall[0])

        # 8x8 grids overlap by 2 positions
        positions = [
            (row, col)
            for row in range(0, height - 7, 6)
            for col in range(0, width - 7, 6)
        ]

        changed = True
        while changed:
            changed = False

            for row, col in positions:
                if self.FillWall(wall, row, col):
                    changed = True

        total = 0

        for row, col in positions:
            runic = "".join(
                wall[row + i][col + j]
                for i in range(2, 6)
                for j in range(2, 6)
            )

            # Only complete words with 16 unique letters are valid
            if (runic.isalpha() and len(set(runic)) == 16):
                total += self.GetRunicPower(runic)

        return total

    def pt1(self, input):
        self.debug(input)

        return self.GetRunicWord(input)

    def pt2(self, input):
        self.debug(input)

        return self.GetTotalRunicPower(input)

    def pt3(self, input):
        self.debug(input)

        return self.BuildShrine(input)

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
