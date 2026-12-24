import unittest

from ..quest17.solution import Solution

solution = Solution(1)

class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
                "*...*",
                "..*..",
                ".....",
                ".....",
                "*.*.."           
                ]
        self.assertEqual(solution.pt1(input), 16, "Oops")

    def test_part2(self):
        self.assertTrue(True, "No tests for part 2")

    def test_part3(self):
        input = [
                ".......................................",
                "..*.......*...*.....*...*......**.**...",
                "....*.................*.......*..*..*..",
                "..*.........*.......*...*.....*.....*..",
                "......................*........*...*...",
                "..*.*.....*...*.....*...*........*.....",
                "......................................."
                ]
        self.assertEqual(solution.pt3(input), 15_624, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
