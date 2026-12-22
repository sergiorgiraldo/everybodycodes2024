import unittest

from ..quest13.solution import Solution

solution = Solution(1)

class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
                "#######",
                "#6769##",
                "S50505E",
                "#97434#",
                "#######"
                ]
        self.assertEqual(solution.pt1(input), 28, "Oops")

    def test_part2(self):
        input = ""
        self.assertTrue(True, "No tests for part 2")

    def test_part3(self):
        input = [
                "SSSSSSSSSSS",
                "S674345621S",
                "S###6#4#18S",
                "S53#6#4532S",
                "S5450E0485S",
                "S##7154532S",
                "S2##314#18S",
                "S971595#34S",
                "SSSSSSSSSSS"           
                ]
        self.assertEqual(solution.pt3(input), 14, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
