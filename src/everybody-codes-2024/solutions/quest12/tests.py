import unittest

from ..quest12.solution import Solution

solution = Solution(1)

class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
                ".............",
                ".C...........",
                ".B......T....",
                ".A......T.T..",
                "============="           
                ]
        self.assertEqual(solution.pt1(input), 13, "Oops")

    def test_part2(self):
        input = [
                ".............",
                ".C...........",
                ".B......H....",
                ".A......T.H..",
                "============="            
        ]
        self.assertEqual(solution.pt2(input), 22, "Oops")

    def test_part3(self):
        input = [
            "6 5",
            "6 7",
            "10 5"
        ]
        self.assertEqual(solution.pt3(input), 11, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
