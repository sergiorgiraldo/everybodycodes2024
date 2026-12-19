import unittest

from ..quest09.solution import Solution

solution = Solution(1)

class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
            2,
            4,
            7,
            16
            ]
        self.assertEqual(solution.pt1(input), 10, "Oops")

    def test_part2(self):
        input = [
            33,
            41,
            55,
            99            
            ]
        self.assertEqual(solution.pt2(input), 10, "Oops")

    def test_part3(self):
        input = [
            156488,
            352486,
            546212,            
            ]
        self.assertEqual(solution.pt3(input), 10_449, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
