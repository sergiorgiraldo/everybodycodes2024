import unittest

from ..quest07.solution import Solution

solution = Solution(1)

class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
            "A:+,-,=,=",
            "B:+,=,-,+",
            "C:=,-,+,+",
            "D:=,=,=,+"
        ]
        self.assertEqual(solution.pt1(input), "BDCA", "Oops")

    def test_part2(self):
        input = [
            "A:+,-,=,=",
            "B:+,=,-,+",
            "C:=,-,+,+",
            "D:=,=,=,+" 
        ]
        map = [
            "S+===",
            "-   +",
            "=+=-+"
        ]
        self.assertEqual(solution.pt2(input, map), "DCBA", "Oops")

    def test_part3(self):
        self.assertTrue(True, "There is no test for part 3")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
