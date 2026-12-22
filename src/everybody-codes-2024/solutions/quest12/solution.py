# puzzle prompt: https://everybody.codes/event/2024/quests/12

import time

from ..base.everybodycodes import *

class Solution(InputAsLinesSolution):
    _year = 2024
    _quest = 12

    _is_debugging = False

    def Parse(self, input):
        launchers = {}
        blocks = []
        towers = []

        rows = [
            line
            for line in input
            if not line.startswith("=")
        ]

        for y, row in enumerate(rows[::-1]):
            for x, char in enumerate(row):
                if char in "ABC":
                    launchers[char] = (x, y)
                elif char == "T":
                    blocks.append((x, y))
                elif char == "H":
                    towers.append((x, y))

        return launchers, blocks, towers

    def ParseMeteors(self, input):
        catapults = [(0, 0), (0, 1), (0, 2)]
        meteors = []
        for line in input:
            x, y = line.split(' ')
            meteors += [(int(x), int(y))]        

        return catapults, meteors

    # The projectile travels in three stages:
    #
    # Diagonally upward for P steps.
    # Horizontally for P steps.
    # Diagonally downward until it reaches the ground (P + height difference).
    #
    # For a projectile launched from (Xl, Yl), the descending trajectory to reach (Xt, Yt) satisfies:
    #
    # Xt = Xl + 3P + Yl - Yt => P = (Xt - Xl - Yl + Yt) / 3
    # This must be an integer division greater than zero
    def GetPower(self, launcher, target):
        xl, yl = launcher
        xt, yt = target

        numerator = xt - xl - yl + yt

        if numerator % 3 != 0:
            return None

        power = numerator // 3

        if power <= 0:
            return None

        # Target must be on the descending trajectory
        if xt < xl + 2 * power:
            return None

        return power

    # difference from parts 1/2 and 3, is that in 1/2 i alawys hit when descendind, now i can hit from other trajectories
    # At collision, the meteor and projectile share the same position s, giving
    # delay = dx - 2*s and altitude = ym - dx + s, where s is the projectile elapsed time.
    # For each trajectory phase (ascending, horizontal, descending), solve for the maximum
    # valid s and integer power, prioritizing the highest altitude and then the lowest ranking.
    def GetPowerMeteor(self, catapult, meteor):
        xc, yc = catapult
        xm, ym = meteor

        dx = xm - xc
        
        offset = ym - dx - yc # vertical offset between the meteor trajectory and the catapult ascending trajectory.

        best = (-1, float("inf"))

        def check(position, power):
            nonlocal best

            if position < 0 or power < 1:
                return

            delay = dx - 2 * position

            if delay < 0:
                return

            altitude = ym - dx + position

            if altitude < 0:
                return

            ranking = power * (yc + 1)

            candidate = (altitude, ranking)

            if (candidate[0], -candidate[1]) > (best[0], -best[1]):
                best = candidate

        max_position = dx // 2
        min_position = max(0, dx - ym)

        # 1. Ascending
        # Projectile: y = ys + s
        # Meteor:     y = ym - dx + s
        # Therefore:  k = 0

        if offset == 0 and max_position >= min_position:
            position = max_position
            power = max(1, position)

            check(position, power)

        # 2. Horizontal
        # Projectile: y = ys + p
        # Therefore:  p = k + s
        #
        # Horizontal phase requires:
        # p <= s <= 2p

        position = max_position
        power = offset + position

        if (
            position >= min_position
            and power >= 1
            and power <= position <= 2 * power
        ):
            check(position, power)

        # 3. Descending
        # Projectile: y = ys + 3p - s
        # Therefore:  3p = k + 2s
        #
        # Descending phase requires:
        # s >= 2p
        # Therefore: s <= -2k

        position = min(max_position, -2 * offset)

        # Find largest s satisfying, 3 because the projectiles have 3 steps, up, linear, down
        # (k + 2s) % 3 == 0
        position -= (position - offset) % 3

        if position >= min_position:
            power = (offset + 2 * position) // 3

            if power >= 1 and position >= 2 * power:
                check(position, power)

        return best
    
    def Shoot(self, input):
        launchers, blocks, towers = self.Parse(input)

        total = 0

        total += self.ChooseShot(launchers, blocks, 1)
        total += self.ChooseShot(launchers, towers, 2)

        return total

    def ChooseShot(self, launchers, targets, shots_needed):
        total = 0

        for target in targets:
            possible_shots = []

            for catapult, position in launchers.items():
                power = self.GetPower(position, target)

                if power is not None:
                    ranking = ("ABC".index(catapult) + 1) * power
                    possible_shots.append((ranking, catapult, power))

            if not possible_shots:
                raise ValueError(f"No valid shot for target {target}")

            # Choose the shot with the lowest ranking
            ranking, catapult, power = min(possible_shots)

            total += ranking * shots_needed

        return total

    def Defend(self, input):
        catapults, meteors = self.ParseMeteors(input)

        total = 0

        for meteor in meteors:
            powers = [self.GetPowerMeteor(catapult, meteor) for catapult in catapults]
            total += max(powers, key = lambda pos: (pos[0], -pos[1]))[1]
        
        return total
    
    def pt1(self, input):
        self.debug(input)

        return self.Shoot(input)

    def pt2(self, input):
        self.debug(input)

        return self.Shoot(input)

    def pt3(self, input):
        self.debug(input)

        return self.Defend(input)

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
