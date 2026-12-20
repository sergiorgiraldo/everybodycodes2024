import unittest

from ..quest08.solution import Solution

solution = Solution(1)


class Tests(unittest.TestCase):
    def test_part1(self):
        input = 13
        self.assertEqual(solution.pt1(input), 21, "Oops")

    def test_part2(self):
        input = 3
        self.assertEqual(solution.pt2(input, True), 27, "Oops")

    def test_part3(self):
        input = 2
        self.assertEqual(solution.pt3(input, True), 2, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")


if __name__ == "__main__":
    unittest.main()
