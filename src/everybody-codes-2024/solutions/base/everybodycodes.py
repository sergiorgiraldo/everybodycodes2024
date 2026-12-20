from abc import ABC, abstractmethod
from pathlib import Path
from pprint import pprint
from typing import final

from ecd import submit


class ECException(Exception):
    pass


# Abstract Solution
class BaseSolution(ABC):
    _year: int
    _quest: int
    _part: int
    _is_debugging: bool = False

    def __init__(
        cls,
        part,
        lines=False,
        csv=False,
        two_dimensional=False,
        int_csvline=False,
        block=False,
        separator=",",
        to_int=False,
    ):
        cls._part = part

        if lines:
            data = cls.read_input()

            if block:
                cls.input = [
                    [int(d) for d in line.splitlines()] if to_int else line.splitlines()
                    for line in data.split("\n\n")
                ]
            elif to_int:
                cls.input = [int(line) for line in data.splitlines()]
            else:
                cls.input = data.splitlines()
        else:
            if csv:
                lines = cls.read_input().splitlines()

                if to_int:
                    cls.input = [
                        [int(d) for d in line.split(separator)] for line in lines
                    ]
                else:
                    cls.input = [line.split(separator) for line in lines]
            else:
                if two_dimensional:
                    lines = cls.read_input().splitlines()

                    cls.input = [list(line) for line in lines]
                else:
                    if int_csvline:  # single line
                        line = cls.read_input().strip()

                        cls.input = [int(d) for d in line.split(separator)]
                    else:
                        if block:  # blocks separated by newline
                            lines = cls.read_input()
                            blocks = lines.split("\n\n")
                            arr = []
                            for i in range(len(blocks)):
                                blocks[i] = blocks[i].strip().split("\n")
                                arr.append(blocks[i])

                            cls.input = arr

                        else:  # if string:
                            if to_int:
                                cls.input = int(cls.read_input())
                            else:
                                cls.input = cls.read_input()

    @property
    def year(self):
        if not hasattr(self, "_year"):
            raise NotImplementedError("explicitly define Solution._year")
        return self._year

    @property
    def quest(self):
        if not hasattr(self, "_quest"):
            raise NotImplementedError("explicitly define Solution._quest")
        return self._quest

    @property
    def part(self):
        if not hasattr(self, "_part"):
            raise NotImplementedError("explicitly define Solution._part")

        if self._part not in (1, 2, 3):
            raise ValueError("Part must be 1, 2 or 3")

        return self._part

    @abstractmethod
    def dummy(self):  # prevent usage of BaseSolution
        pass

    @final
    def read_input(self) -> str:
        """
        handles locating, reading, and parsing input files
        """
        filename = f"input{self._part}.txt"

        input_file = Path(
            Path(
                str(Path(__file__).parent.parent) + "/quest" + str(self._quest).zfill(2)
            ),
            filename,
        )

        if not input_file.exists():
            raise ECException(
                f'Failed to find an input file at path "./{input_file.relative_to(Path.cwd())}". You can run `./start --year {self.year} {self.quest}` to create it.'
            )

        data = input_file.read_text().strip("\n")

        if not data:
            raise ECException(
                f'Found a file at path "./{input_file.relative_to(Path.cwd())}", but it was empty. Make sure to paste some input!'
            )
        return data

    @final
    def save(self, part, res, tm):
        answer_path = Path(
            Path(
                str(Path(__file__).parent.parent) + "/quest" + str(self._quest).zfill(2)
            ),
            f"ans_{part}.txt",
        )

        if Path.exists(answer_path):
            Path.open(answer_path, "w").close()  # always overwrite

        with answer_path.open("a") as f:
            f.write(res + "\n")
            f.write(int(tm * 1000).__str__() + " msecs")

    @final
    def submit_puzzle(self, part, res):
        submit(quest=self._quest, event=2024, part=part, answer=res)

    @final
    def debug(self, *objects, trailing_newline=False):
        if not self._is_debugging:
            return

        for o in objects:
            pprint(o)

        if trailing_newline:
            print()

    def solve(self, part, res, tm, submit_to_ec=True):
        print(f"Part {part} :: {res}")

        if self._is_debugging:
            print("********** Debug mode, skipping submission **********")
        else:
            self.save(part, str(res), tm)

            if submit_to_ec:
                self.submit_puzzle(part, res)


# Concrete Solutions
class InputAsStringSolution(BaseSolution):
    def __init__(self, part, to_int=False):
        super().__init__(
            part=part,
            lines=False,
            csv=False,
            two_dimensional=False,
            int_csvline=False,
            block=False,
            separator=",",
            to_int=to_int,
        )

    def dummy(self):
        pass


class InputAsLinesSolution(BaseSolution):
    def __init__(self, part, to_int=False, block=False):
        super().__init__(
            part=part,
            lines=True,
            csv=False,
            two_dimensional=False,
            int_csvline=False,
            block=block,
            separator=",",
            to_int=to_int,
        )

    def dummy(self):
        pass


class InputAsCSVSolution(BaseSolution):
    def __init__(self, part, separator=",", to_int=False):
        super().__init__(
            part=part,
            lines=False,
            csv=True,
            two_dimensional=False,
            int_csvline=False,
            block=False,
            separator=separator,
            to_int=to_int,
        )

    def dummy(self):
        pass


class InputAsIntCSVLineSolution(BaseSolution):
    def __init__(self, part, separator=","):
        super().__init__(
            part=part,
            lines=False,
            csv=False,
            two_dimensional=False,
            int_csvline=True,
            block=False,
            separator=separator,
            to_int=False,
        )

    def dummy(self):
        pass


class InputAs2DSolution(BaseSolution):
    def __init__(self, part):
        super().__init__(
            part=part,
            lines=False,
            csv=False,
            two_dimensional=True,
            int_csvline=False,
            block=False,
            separator=",",
            to_int=False,
        )

    def dummy(self):
        pass


class InputAsBlockSolution(BaseSolution):
    def __init__(self, part):
        super().__init__(
            part=part,
            lines=False,
            csv=False,
            two_dimensional=False,
            int_csvline=False,
            block=True,
            separator=",",
            to_int=False,
        )

    def dummy(self):
        pass
