# puzzle prompt: https://everybody.codes/event/2024/quests/5

import time

from ..base.everybodycodes import *


class Solution(InputAsLinesSolution):
    _year = 2024
    _quest = 5

    _is_debugging = False

    def Parse(self, input):
        dance_floor = [[int(val) for val in line.split()] for line in input]

        dance_floor = [
            [dance_floor[j][i] for j in range(len(dance_floor))]
            for i in range(len(dance_floor[0]))
        ]

        return dance_floor

    def Clap(self, dance_floor, current_row):
        # the person I want to insert gets removed from the row
        person = dance_floor[current_row].pop(0)

        # move to the next row, overflow to 0
        current_row = (current_row + 1) % len(dance_floor)

        # the length of the row I will insert the person into
        row_len = len(dance_floor[current_row])

        # how many steps are left over after traversing the row a single time
        left_over = person % row_len

        # how many times I traversed the row
        current_mod = person // row_len

        # if the steps are 0, the last traversal of the row is the one I want
        if left_over == 0:
            left_over = row_len
            current_mod -= 1

        if (
            current_mod % 2 == 0
        ):  # I traversed the row an even amount (from front to back)
            dance_floor[current_row].insert(
                left_over - 1, person
            )  # insert person before
        else:  # I traversed the row an odd amount (from back to front)
            dance_floor[current_row].insert(
                row_len - left_over + 1, person
            )  # insert person after

        return int("".join([str(val[0]) for val in dance_floor]))

    def Shout(self, input):
        dance_floor = self.Parse(input)

        current_row = 0

        for _ in range(1, 11):  # magic number from the puzzle
            number = self.Clap(dance_floor, current_row)

            # move to the next row, overflow to 0
            current_row = (current_row + 1) % len(dance_floor)

        return number

    def Get2024thNumber(self, input):
        dance_floor = self.Parse(input)

        shout_count = dict()
        current_row = 0
        round = 1

        while True:
            number = self.Clap(dance_floor, current_row)

            shout_count[number] = shout_count.get(number, 0) + 1

            if shout_count[number] == 2024:  # magic number from the puzzle
                return round * number

            # move to the next row, overflow to 0
            current_row = (current_row + 1) % len(dance_floor)

            round += 1

    # i assume there will be a loop at some point, my halt point
    def DanceForever(self, input):
        dance_floor = self.Parse(input)

        current_row = 0
        highest = 0
        seen = set()

        while True:
            number = self.Clap(dance_floor, current_row)

            state = "".join("".join(str(val) for val in row) for row in dance_floor)

            if state in seen:
                break

            seen.add(state)
            highest = max(number, highest)

            # move to the next row, overflow to 0
            current_row = (current_row + 1) % len(dance_floor)

        return highest

    def pt1(self, input):
        self.debug(input)

        return self.Shout(input)

    def pt2(self, input):
        self.debug(input)

        return self.Get2024thNumber(input)

    def pt3(self, input):
        self.debug(input)

        return self.DanceForever(input)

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
