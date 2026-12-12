import logging
from collections import defaultdict, deque  # noqa E401

from reader import get_data, set_logging, timeit

runtest = False
stardate = "03"
year = "2026"

set_logging(runtest)
data = get_data(stardate, year, runtest)
data2 = data[:]


def detect_square(x: int, y: int, data) -> int:
    result = 0
    for x1 in range(x+1, len(data[y])):
        if data[y][x1] == "#":
            delta = x1 - x
            if y + delta >= len(data):
                continue
            if data[y+delta][x] == "#" \
                and data[y+delta][x1] == "#":
                # print(f"({x}, {y}), ({x1}, {y+delta})")
                result += 1
    return result

@timeit
def star1(data):
    logging.debug("running star 1")
    result = 0
    for y in range(len(data)):
        for x in range(len(data[y])):
            if data[y][x] == "#":
                result += detect_square(x, y, data)
    print(result)


@timeit
def star2(data):
    logging.debug("running star 2")


star1(data)
star2(data2)
