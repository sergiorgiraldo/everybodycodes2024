import unittest

from ..quest02.solution import Solution

solution = Solution(1)

class Tests(unittest.TestCase):
    def test_part1(self):
        input = [
            "WORDS:THE,OWE,MES,ROD,HER",
            "",
            "AWAKEN THE POWER ADORNED WITH THE FLAMES BRIGHT IRE"
            ]
        self.assertEqual(solution.pt1(input), 4, "Oops")

        input = [
            "WORDS:THE,OWE,MES,ROD,HER",
            "",
            "THE FLAME SHIELDED THE HEART OF THE KINGS"
            ]
        self.assertEqual(solution.pt1(input), 3, "Oops")

        input = [
            "WORDS:THE,OWE,MES,ROD,HER",
            "",
            "THERE IS THE END"
            ]
        self.assertEqual(solution.pt1(input), 3, "Oops")

    def test_part2(self):
        input = [
            "WORDS:THE,OWE,MES,ROD,HER,QAQ",
            "",
            "AWAKEN THE POWE ADORNED WITH THE FLAMES BRIGHT IRE",
            "THE FLAME SHIELDED THE HEART OF THE KINGS",
            "POWE PO WER P OWE R",
            "THERE IS THE END",
            "QAQAQ"
        ]
        self.assertEqual(solution.pt2(input), 42, "Oops")

    def test_part3(self):
        input = [
            "WORDS:THE,OWE,MES,ROD,RODEO",
            "",
            "HELWORLT",
            "ENIGWDXL",
            "TRODEOAL"            
        ]
        self.assertEqual(solution.pt3(input), 10, "Oops")

    def test_sanity_check(self):
        self.assertEqual(1 + 1, 2, "Oops")

if __name__ == "__main__":
    unittest.main()
