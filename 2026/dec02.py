import logging
from collections import defaultdict, deque  # noqa E401

from reader import get_data, set_logging, timeit

runtest = False
stardate = "02"
year = "2026"


set_logging(runtest)
data = get_data(stardate, year, runtest)
data2 = data[:]

if runtest:
    data = "vvvvvv"

@timeit
def star1(data):
    logging.debug("running star 1")
    steps = {
        "rr": 6,
        "ro": 1,
        "ry": 2,
        "rg": 3,
        "rb": 4,
        "rv": 5,

        "or": 5,
        "oo": 6,
        "oy": 1,
        "og": 2,
        "ob": 3,
        "ov": 4,

        "yr": 4,
        "yo": 5,
        "yy": 6,
        "yg": 1,
        "yb": 2,
        "yv": 3,

        "gr": 3,
        "go": 4,
        "gy": 5,
        "gg": 6,
        "gb": 1,
        "gv": 2,

        "br": 2,
        "bo": 3,
        "by": 4,
        "bg": 5,
        "bb": 6,
        "bv": 1,

        "vr": 1,
        "vo": 2,
        "vy": 3,
        "vg": 4,
        "vb": 5,
        "vv": 6,
    }
    walked = 0
    for i, c in enumerate(data):
        if i == 0:
            n = "r"
        else:
            n = data[i-1]
        move = n + c
        walked += steps[move]
        if runtest:
            print(f"Walked from {move[0]} -> {move[1]} ({steps[move]} steps)")

    print(walked)




@timeit
def star2(data):
    # data = "roygbvroygbvroygbv"
    logging.debug("running star 2")
    # waypoints = "roygbv"
    new_p = []
    for n in "rvbgyo":
        for c in data:
            if c == n:
                new_p.append(c)
    new_p = "".join(new_p)
    # print(new_p)
    star1(new_p)


star1(data[0])
star2(data2[0])
