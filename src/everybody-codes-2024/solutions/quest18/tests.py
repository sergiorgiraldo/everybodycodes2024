import unittest

from ..quest18.solution import Solution

solution = Solution(1)

class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
                "##########",
                "..#......#",
                "#.P.####P#",
                "#.#...P#.#",
                "##########"           
                ]
        self.assertEqual(solution.pt1(input), 11, "Oops")

    def test_part2(self):
        input = [
                "#######################",
                "...P..P...#P....#.....#",
                "#.#######.#.#.#.#####.#",
                "#.....#...#P#.#..P....#",
                "#.#####.#####.#########",
                "#...P....P.P.P.....P#.#",
                "#.#######.#####.#.#.#.#",
                "#...#.....#P...P#.#....",
                "#######################"            
                ]
        self.assertEqual(solution.pt2(input), 21, "Oops")

    def test_part3(self):
        input = [
            "##########",
            "#.#......#",
            "#.P.####P#",
            "#.#...P#.#",
            "##########"
            ]
        self.assertEqual(solution.pt3(input), 12, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
