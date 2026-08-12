import logging
from collections import defaultdict, deque  # noqa E401

from reader import get_data, set_logging, timeit

runtest = False
stardate = "09"
year = "2025"

set_logging(runtest)
data = get_data(stardate, year, runtest)
data2 = data[:]

class Coord:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
    def __repr__(self):
        return f"Coord({self.x}, {self.y})"

    def area(self, other) -> int:
        return (abs(self.x - other.x) + 1) * (abs(self.y - other.y) + 1)

@timeit
def star1(data):
    logging.debug("running star 1")
    largest_area = 0
    for i in range(len(data)):
        c1 = Coord(*[int(x) for x in data[i].split(",")])
        for j in range(i + 1, len(data)):
            c2 = Coord(*[int(x) for x in data[j].split(",")])
            a = c1.area(c2)
            if a > largest_area:
                largest_area = a
                logging.debug(f"New largest area: {largest_area} between {c1} and {c2}")

    logging.info(f"star 1: {largest_area}")


@timeit
def star2(data):
    logging.debug("running star 2")


star1(data)
star2(data2)
