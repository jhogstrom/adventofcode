import logging
import re  # noqa E401

from reader import get_data, set_logging, timeit

runtest = False
stardate = "12"
year = "2025"

set_logging(runtest)
data = get_data(stardate, year, runtest)
data2 = data[:]


@timeit
def star1(data):
    logging.debug("running star 1")
    res = 0
    for line in data:
        if re.match(r"^\d*x\d*: ", line):
            parts = line.split(":")
            rect_part = list(map(int, parts[0].strip().split("x")))
            rectangle = rect_part[0] * rect_part[1]
            pieces = list(map(int, parts[1].strip().split(" ")))
            pieces_area = sum(pieces) * 9
            if pieces_area <= rectangle:
                res += 1

    logging.info(f"star 1: {res}")
    return res


@timeit
def star2(data):
    logging.debug("running star 2")


star1(data)
star2(data2)
