import unittest

from ..quest06.solution import Solution

solution = Solution(1)


class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
            "RR:A,B,C",
            "A:D,E",
            "B:F,@",
            "C:G,H",
            "D:@",
            "E:@",
            "F:@",
            "G:@",
            "H:@",
        ]
        self.assertEqual(solution.pt1(input), "RRB@", "Oops")

    def test_part2(self):
        self.assertTrue(True, "There is no test for part 2")

    def test_part3(self):
        self.assertTrue(True, "There is no test for part 3")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")


if __name__ == "__main__":
    unittest.main()
