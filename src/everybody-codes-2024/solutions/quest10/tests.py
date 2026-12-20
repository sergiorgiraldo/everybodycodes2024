import unittest

from ..quest10.solution import Solution

solution = Solution(1)

class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
                "**PCBS**",
                "**RLNW**",
                "BV....PT",
                "CR....HZ",
                "FL....JW",
                "SG....MN",
                "**FTZV**",
                "**GMJH**"            
            ]
        self.assertEqual(solution.pt1(input), "PTBVRCZHFLJWGMNS", "Oops")

    def test_part2(self):
        input = "PTBVRCZHFLJWGMNS"
        self.assertEqual(solution.GetRunicPower(input), 1851, "Oops")

    def test_part3(self):
        input = [
                "**XFZB**DCST**",
                "**LWQK**GQJH**",
                "?G....WL....DQ",
                "BS....H?....CN",
                "P?....KJ....TV",
                "NM....Z?....SG",
                "**NSHM**VKWZ**",
                "**PJGV**XFNL**",
                "WQ....?L....YS",
                "FX....DJ....HV",
                "?Y....WM....?J",
                "TJ....YK....LP",
                "**XRTK**BMSP**",
                "**DWZN**GCJV**"            
            ]
        self.assertEqual(solution.pt3(input), 3889, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
