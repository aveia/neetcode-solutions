# car fleet
# https://neetcode.io/problems/car-fleet/question
# code by aveia@github
# starred

class Solution:
    # def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
    #     from dataclasses import dataclass

    #     @dataclass
    #     class Car:
    #         pos: int
    #         speed: int
    #         fleet: int
    #         ttt: float # time to target

    #     cars = [
    #         Car(position[i], speed[i], i, (target - position[i]) / speed[i])
    #         for i in range(len(speed))
    #     ]
    #     cars.sort(key=lambda c: (c.pos, -c.speed))

    #     for i in range(len(speed) - 1, 0, -1):

    #         front = cars[i]
    #         rear = cars[i - 1]

    #         if rear.ttt <= front.ttt:
    #             rear.fleet = front.fleet
    #             rear.ttt = front.ttt

    #     fleets = set()
    #     for car in cars:
    #         fleets.add(car.fleet)

    #     return len(fleets)

    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        qty_cars = len(position)

        time2target = list(map(lambda t: t[1], sorted(
            (position[i], (target - position[i]) / speed[i])
            for i in range(qty_cars))))

        fleets = qty_cars

        for i in range(qty_cars - 1, 0, -1):
            if time2target[i - 1] <= time2target[i]:
                time2target[i - 1] = time2target[i]
                fleets -= 1

        return fleets
