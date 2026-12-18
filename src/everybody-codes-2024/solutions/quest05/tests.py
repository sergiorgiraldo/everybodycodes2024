import unittest

from ..quest05.solution import Solution

solution = Solution(1)

class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
            "2 3 4 5",
            "3 4 5 2",
            "4 5 2 3",
            "5 2 3 4"
        ]
        self.assertEqual(solution.pt1(input), 2323, "Oops")

    def test_part2(self):
        input = [
            "2 3 4 5",
            "6 7 8 9"
        ]
        self.assertEqual(solution.pt2(input), 50_877_075, "Oops")

    def test_part3(self):
        input = [
            "2 3 4 5",
            "6 7 8 9"
        ]
        self.assertEqual(solution.pt3(input), 6584, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
