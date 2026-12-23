import unittest

from ..quest15.solution import Solution

solution = Solution(1)

class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
                "#####.#####",
                "#.........#",
                "#.######.##",
                "#.........#",
                "###.#.#####",
                "#H.......H#",
                "###########"            
                ]
        self.assertEqual(solution.pt1(input), 26, "Oops")

    def test_part2(self):
        input = [
                "##########.##########",
                "#...................#",
                "#.###.##.###.##.#.#.#",
                "#..A#.#..~~~....#A#.#",
                "#.#...#.~~~~~...#.#.#",
                "#.#.#.#.~~~~~.#.#.#.#",
                "#...#.#.B~~~B.#.#...#",
                "#...#....BBB..#....##",
                "#C............#....C#",
                "#####################"           
                ]
        self.assertEqual(solution.pt2(input), 38, "Oops")

    def test_part3(self):
        input = ""
        self.assertTrue(True, "No tests for part 3")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
