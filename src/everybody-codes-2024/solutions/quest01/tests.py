import unittest

from ..quest01.solution import Solution

solution = Solution()

class Tests(unittest.TestCase):
    def test_part1(self):
        input = "ABBAC"
        self.assertEqual(solution.pt1(input), 5, "Oops")

    def test_part2(self):
        input = "AxBCDDCAxD"
        self.assertEqual(solution.pt2(input), 28, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
