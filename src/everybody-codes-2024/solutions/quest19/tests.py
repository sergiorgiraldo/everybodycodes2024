import unittest

from ..quest19.solution import Solution

solution = Solution(1)

class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
                "LR",
                "",
                ">-IN-",
                "-----",
                "W---<"            
                ]
        self.assertEqual(solution.pt1(input), "WIN", "Oops")

    def test_part2(self):
        input = [
                "RRLL",
                "",
                "A.VI..>...T",
                ".CC...<...O",
                ".....EIB.R.",
                ".DHB...YF..",
                ".....F..G..",
                "D.H........"            
                ]
        self.assertEqual(solution.pt2(input), "VICTORY", "Oops")

    def test_part3(self):
        self.assertTrue(True, "No tests for part 3")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
