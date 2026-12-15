class CountSquares:

    def __init__(self):
        self.points = Counter()

    def add(self, point: List[int]) -> None:
        self.points[tuple(point)] += 1

    def count(self, point: List[int]) -> int:
        x1,y1 = point
        tot = 0
        for point2 in self.points:
            x2,y2 = point2
            if x1 != x2 and y1 != y2 and abs(x2 - x1) == abs(y1 - y2):
                tot += self.points[(x2,y2)] * self.points[(x1,y2)] * self.points[(x2,y1)]
        return tot
