class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)
        fleets = 0
        current_time = 0
        for p, s in cars:
            time = (target - p) / s
            if time > current_time:
                fleets += 1
                current_time = time
        return fleets