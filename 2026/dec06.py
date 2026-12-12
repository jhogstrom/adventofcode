import logging
from collections import defaultdict, deque
from pprint import pprint
from typing import Dict, Set  # noqa E401

from reader import get_data, set_logging, timeit

runtest = not True
stardate = "06"
year = "2026"

set_logging(runtest)
data = get_data(stardate, year, runtest)
data2 = data[:]

def get_next(c, grid):
    for n in grid[c]:
        if len(grid[n]) <= 3:
            return n
    return None


def remove_edge_from_corner(corners: Dict[int, Set], grid: Dict[int, Set[int]]) -> Dict[int, Set[int]]:
    s = set()
    s.remove
    for c in corners:
        cur = c
        while True:
            next = get_next(cur, grid)
            if next is None:
                break
            grid[cur].remove(next)
            grid[next].remove(cur)
            cur = next
    return grid


@timeit
def star1(data):
    logging.debug("running star 1")
    grid = defaultdict(set)
    for _ in data:
        n, conn = _.split("-")
        n = int(n)
        conn = [int(c) for c in conn.split(",")]
        for c in conn:
            grid[n].add(c)
            grid[c].add(n)

    c = 0
    while len(grid) > 1:
        # print("Grid size:", len(grid))
        corners = {k: v for k, v in grid.items() if len(v) == 2}
        grid = remove_edge_from_corner(corners, grid)
        edges = [_ for _ in grid if len(grid[_]) <= 1]
        for e in edges:
            for _ in grid[e]:
                grid[_].remove(e)
            grid.pop(e)


    print("Mid node:", list(grid.keys())[0])


@timeit
def star2(data):
    logging.debug("running star 2")


star1(data)
star2(data2)
