# puzzle prompt: https://everybody.codes/event/2024/quests/16

import math
import time
from collections import Counter

from ..base.everybodycodes import *


class Solution(InputAsLinesSolution):
    _year = 2024
    _quest = 16

    _is_debugging = False

    def Parse(self, input):
        wheels = [int(x) for x in input[0].split(",")]
        cat_faces: list[list[str]] = []
        cat_faces_counter = []
        for line in input[2:]:
            faces = [line[i : i + 3] for i in range(0, len(line) - 2, 4)]
            for i in range(len(faces)):
                if len(cat_faces) <= i:
                    cat_faces.append([])
                    cat_faces_counter.append(0)

                if faces[i].strip() != "":
                    cat_faces[i].append(faces[i])
                    cat_faces_counter[i] += 1

        return wheels, cat_faces, cat_faces_counter

    def Spin(self, wheels, cat_faces_counter):
        rotations = [0 for _ in range(len(wheels))]

        for i, rotation in enumerate(wheels):
            rotations[i] = (rotation * 100) % cat_faces_counter[
                i
            ]  # magic number from the puzzle

        return rotations

    def Get100thFace(self, input):
        wheels, cat_faces, cat_faces_counter = self.Parse(input)

        final_faces = self.Spin(wheels, cat_faces_counter)

        res = " ".join([cat_faces[i][final_faces[i]] for i in range(len(cat_faces))])

        return res

    # each wheel has a fixed nb of faces and advances by a fixed nb after every rotation, the machine will repeat the outcome
    # LCM gives a number of rotations after which every wheel returns to its initial position
    # total_coins = (coins_per_cycle * cycles) + remainder
    def GetTotalCoins(self, input):
        wheels, cat_faces, cat_faces_counter = self.Parse(input)

        rotation_amounts = 202_420_242_024  # magic number from the puzzle

        lcm = math.lcm(*cat_faces_counter)
        full_cycles = rotation_amounts // lcm
        remainder = rotation_amounts % lcm

        intermediate_coins = [0]

        for i in range(1, lcm + 1):
            curr_cat_faces = [
                cat_faces[j][(wheels[j] * i) % cat_faces_counter[j]]
                for j in range(len(cat_faces))
            ]
            current_coins = self.GetCurrentCoins(curr_cat_faces)
            intermediate_coins.append(intermediate_coins[i - 1] + current_coins)

        return intermediate_coins[lcm] * full_cycles + intermediate_coins[remainder]

    def GetCurrentCoins(self, cat_faces):
        symbols = (symbol for face in cat_faces for symbol in (face[0], face[2]))

        seen = Counter(symbols)

        return sum(max(0, count - 2) for count in seen.values())

    def PlayNewMachine(self, input, decider_fn):
        wheels, cat_faces, cat_faces_counter = self.Parse(input)

        rotation_amounts = 256

        dp = dict()
        stack = []
        stack.append(([0] * len(cat_faces), rotation_amounts))

        while stack:
            indexes, rotation_amount = stack.pop()
            key = (tuple(indexes), rotation_amount)
            if key in dp:
                continue
            if rotation_amount == 0:
                dp[key] = 0
                continue

            no_action_indexes = self.RightPull(indexes, wheels, cat_faces_counter)
            pull_indexes = self.RightPull(
                self.LeftPull(indexes, cat_faces_counter), wheels, cat_faces_counter
            )
            push_indexes = self.RightPull(
                self.LeftPush(indexes, cat_faces_counter), wheels, cat_faces_counter
            )

            next_keys = [
                (tuple(no_action_indexes), rotation_amount - 1),
                (tuple(pull_indexes), rotation_amount - 1),
                (tuple(push_indexes), rotation_amount - 1),
            ]

            if any(k not in dp for k in next_keys):
                stack.append((indexes, rotation_amount))
                for k in next_keys:
                    if k not in dp:
                        stack.append(k)
                continue

            no_action_coins = self.GetCurrentCoins(
                self.GetCatFaces(no_action_indexes, cat_faces)
            )
            pull_coins = self.GetCurrentCoins(self.GetCatFaces(pull_indexes, cat_faces))
            push_coins = self.GetCurrentCoins(self.GetCatFaces(push_indexes, cat_faces))

            no_action_continue = (
                no_action_coins + dp[(tuple(no_action_indexes), rotation_amount - 1)]
            )
            pull_continue = pull_coins + dp[(tuple(pull_indexes), rotation_amount - 1)]
            push_continue = push_coins + dp[(tuple(push_indexes), rotation_amount - 1)]

            score = decider_fn(no_action_continue, pull_continue, push_continue)

            dp[key] = score

        return dp[(tuple([0] * len(cat_faces)), rotation_amounts)]

    def RightPull(self, indexes, wheels, cat_faces_counter):
        return [
            (indexes[i] + wheels[i]) % cat_faces_counter[i] for i in range(len(indexes))
        ]

    def LeftPull(self, indexes, cat_faces_counter):
        return [(indexes[i] + 1) % cat_faces_counter[i] for i in range(len(indexes))]

    def LeftPush(self, indexes, cat_faces_counter):
        return [(indexes[i] - 1) % cat_faces_counter[i] for i in range(len(indexes))]

    def GetCatFaces(self, indexes, cat_faces):
        return [cat_faces[i][indexes[i]] for i in range(len(cat_faces))]

    def EvaluateNewMachine(self, input):
        max_score = self.PlayNewMachine(input, max)
        min_score = self.PlayNewMachine(input, min)

        return f"{max_score} {min_score}"

    def pt1(self, input):
        self.debug(input)

        return self.Get100thFace(input)

    def pt2(self, input):
        self.debug(input)

        return self.GetTotalCoins(input)

    def pt3(self, input):
        self.debug(input)

        return self.EvaluateNewMachine(input)

    def part_1(self):
        start_time = time.time()

        res = self.pt1(self.input)

        end_time = time.time()

        self.solve("1", res, (end_time - start_time))

    def part_2(self):
        start_time = time.time()

        res = self.pt2(self.input)

        end_time = time.time()

        self.solve("2", res, (end_time - start_time))

    def part_3(self):
        start_time = time.time()

        res = self.pt3(self.input)

        end_time = time.time()

        self.solve("3", res, (end_time - start_time))


if __name__ == "__main__":
    solution = Solution(1)
    solution.part_1()

    solution = Solution(2)
    solution.part_2()

    solution = Solution(3)
    solution.part_3()
