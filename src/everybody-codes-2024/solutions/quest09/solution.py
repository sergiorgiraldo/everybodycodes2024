# puzzle prompt: https://everybody.codes/event/2024/quests/9

import time

from ..base.everybodycodes import *


class Solution(InputAsLinesSolution):
    _year = 2024
    _quest = 9

    _is_debugging = False

    def FillWithBeetles(self, input):
        stamps = [10, 5, 3, 1]  # magic numbers from puzzle
        total = 0

        for sparkball in input:
            brightness = 0
            beetles = 0

            while brightness != sparkball:
                for stamp in stamps:
                    if brightness + stamp <= sparkball:
                        brightness += stamp
                        beetles += 1
                        break

            total += beetles

        return total

    # greedy algorithm works with part 1 but not for part 2
    # with the stamps for part 2, a sparkball with greedy would give 3 * 10 + 1 (4)
    # but i could use 25 + 16 (2)
    def FillWithBeetles_Optimal(self, input):
        stamps = [30, 25, 24, 20, 16, 15, 10, 5, 3, 1]  # magic numbers from puzzle
        total = 0
        memoize = dict()

        for sparkball in input:
            total += self.FindMinimal(stamps, sparkball, memoize)

        return total

    def FindMinimal(self, stamps, total, memoize):
        if total == 0:
            return 0
        elif total < 0:
            return 999_999  # big enough
        elif total in memoize:
            return memoize[total]

        min_beetle_count = 999_999  # big enough

        for stamp in stamps:
            min_beetle_count = min(
                min_beetle_count, 1 + self.FindMinimal(stamps, total - stamp, memoize)
            )

        memoize[total] = min_beetle_count

        return min_beetle_count

    def FillWithBeetles_Splitting(self, input):
        stamps = [
            1,
            3,
            5,
            10,
            15,
            16,
            20,
            24,
            25,
            30,
            37,
            38,
            49,
            50,
            74,
            75,
            100,
            101,
        ]  # magic numbers from puzzle

        total = 0
        biggest_sparkball = max(input)

        memoize = [999_999] * (biggest_sparkball + 1)
        memoize[0] = 0

        # calculates the minimum number of beetles needed for every possible sparkball value
        for sparkball in range(1, biggest_sparkball + 1):
            for stamp in stamps:
                if sparkball >= stamp:
                    memoize[sparkball] = min(
                        memoize[sparkball], memoize[sparkball - stamp] + 1
                    )

        for sparkball in input:
            min_sparkball = 999_999

            lower = sparkball // 2
            higher = sparkball // 2

            if sparkball % 2 == 1:
                higher += 1

            for splitted_sparkball in range(0, stamps[-1] // 2):
                min_sparkball = min(
                    min_sparkball,
                    memoize[lower + splitted_sparkball]
                    + memoize[higher - splitted_sparkball],
                )

            total += min_sparkball

        return total

    def pt1(self, input):
        self.debug(input)

        return self.FillWithBeetles(input)

    def pt2(self, input):
        self.debug(input)

        return self.FillWithBeetles_Optimal(input)

    def pt3(self, input):
        self.debug(input)

        return self.FillWithBeetles_Splitting(input)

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
    solution = Solution(1, to_int=True)
    solution.part_1()

    solution = Solution(2, to_int=True)
    solution.part_2()

    solution = Solution(3, to_int=True)
    solution.part_3()
