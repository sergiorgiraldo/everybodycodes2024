import unittest

from ..quest16.solution import Solution

solution = Solution(1)

class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
                "1,2,3",
                "",
                "^_^ -.- ^,-",
                ">.- ^_^ >.<",
                "-_- -.- >.<",
                "    -.^ ^_^",
                "    >.>     ",       
                ]
        self.assertEqual(solution.pt1(input), ">.- -.- ^,-", "Oops")

    def test_part2(self):
        input = [
                "1,2,3",
                "",
                "^_^ -.- ^,-",
                ">.- ^_^ >.<",
                "-_- -.- >.<",
                "    -.^ ^_^",
                "    >.>    "     
                ]
        self.assertEqual(solution.pt2(input), 280_014_668_134, "Oops")

    def test_part3(self):
        input = [
                "1,2,3",
                "",
                "^_^ -.- ^,-",
                ">.- ^_^ >.<",
                "-_- -.- ^.^",
                "    -.^ >.<",
                "    >.>    "       
                ]
        self.assertEqual(solution.pt3(input), "627 128", "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
