import unittest

from ..quest14.solution import Solution

solution = Solution(1)

class Tests(unittest.TestCase):
    def test_part1(self):
        input = ["U5,R3,D2,L5,U4,R5,D2"]
        self.assertEqual(solution.pt1(input), 7, "Oops")

    def test_part2(self):
        input = [
                "U5,R3,D2,L5,U4,R5,D2",
                "U6,L1,D2,R3,U2,L1"            
                ]
        self.assertEqual(solution.pt2(input), 32, "Oops")

    def test_part3(self):
        input = [
                "U5,R3,D2,L5,U4,R5,D2",
                "U6,L1,D2,R3,U2,L1"        
                ]
        self.assertEqual(solution.pt3(input), 5, "Oops")

        input = [
                "U20,L1,B1,L2,B1,R2,L1,F1,U1",
                "U10,F1,B1,R1,L1,B1,L1,F1,R2,U1",
                "U30,L2,F1,R1,B1,R1,F2,U1,F1",
                "U25,R1,L2,B1,U1,R2,F1,L2",
                "U16,L1,B1,L1,B3,L1,B1,F1"           
                ]
        self.assertEqual(solution.pt3(input), 46, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
