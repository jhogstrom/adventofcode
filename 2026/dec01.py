import logging
from collections import defaultdict, deque
from pprint import pprint  # noqa E401

from reader import get_data, set_logging, timeit

runtest = False
stardate = "01"
year = "2026"

set_logging(runtest)
data = get_data(stardate, year, runtest)
data2 = data[:]


@timeit
def star1(data):
    logging.debug("running star 1")
    d = defaultdict(int)
    for _ in data:
        d[int(_)] += 1

    l = sorted(d, key=lambda k: d[k], reverse=True)
    result = l[0] * l[1] * l[2]
    print(result)


@timeit
def star2(data):
    logging.debug("running star 2")
    d = defaultdict(int)
    for _ in data:
        d[int(_)] += 1

    l = sorted(d, key=lambda k: d[k], reverse=False)
    result = l[0] * l[1] * l[2]
    print(result)


star1(data)
star2(data2)
