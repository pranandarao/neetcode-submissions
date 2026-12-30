class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = list(zip(position, speed))
        cars = sorted(cars, key=lambda x: -x[0])

        s = []

        for car in cars:
            t = (target - car[0])/car[1]
            if len(s) == 0 or t > s[-1]:
                s.append(t)
        return len(s)