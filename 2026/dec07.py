import logging
from collections import defaultdict, deque
from pprint import pprint
from typing import Tuple  # noqa E401

from reader import get_data, set_logging, timeit

runtest = not True
stardate = "07"
year = "2026"

set_logging(runtest)
data = get_data(stardate, year, runtest)
data2 = data[:]

BETWEEN = 0
ISAT = 1
FROM = 2

class Node:
    def __init__(self, s: str):
        self.orig = s
        parts = s.split()
        self.name = parts[0]
        self.resolved = False
        self.coordinates = None
        self.dependees = []
        self.delta = None
        if "is between" in s:
            self.op = BETWEEN
            self.dependees = [parts[-1], parts[-3]]
        elif "is at" in s:
            self.op = ISAT
            self.coordinates = [int(_) for _ in parts[-1].split(",")]
        elif "from" in s:
            self.op = FROM
            self.dependees = [parts[-1]]
            self.delta = [int(_) for _ in parts[2].split(",")]
        else:
            raise ValueError(f"Unknown operation: {s}")

    def __str__(self):
        return self.orig

    def __repr__(self):
        return f"{self.orig} - {self.resolved}"

    def resolve(self, nodes):
        print(f"Resolving {self.name}")
        if self.resolved:
            return
        if self.op == ISAT:
            self.resolved = True
        elif self.op == BETWEEN:
            c1 = nodes[self.dependees[0]].coord(nodes)
            c2 = nodes[self.dependees[1]].coord(nodes)
            self.coordinates = [
                min(c1[0], c2[0]) + abs(c1[0] - c2[0]) // 2, 
                min(c1[1], c2[1]) + abs(c1[1] - c2[1]) // 2]
            self.resolved = True
        elif self.op == FROM:
            c1 = nodes[self.dependees[0]].coord(nodes)
            self.coordinates = [
                c1[0] + self.delta[0], 
                c1[1] + self.delta[1]]
            self.resolved = True
        else:
            raise ValueError("Unknown operation")
        print(f"Resolved {self.name} -> {self.coordinates}")
        # return self.coordinates

    def coord(self, nodes) -> Tuple[int]:
        if not self.resolved:
            self.resolve(nodes)
        return self.coordinates
        

nodes = {}

@timeit
def star1(data):
    logging.debug("running star 1")
    nodes = {_.split()[0]: Node(_) for _ in data}
    c = nodes["SHOVEL"].coord(nodes)
    print(f"SHOVEL: {c[0]},{c[1]}")
    # print(nodes["SHOVEL"].coord(nodes))



@timeit
def star2(data):
    logging.debug("running star 2")
    nodes = {_.split()[0]: Node(_) for _ in data}
# WGD is between X and TDWW
    c1 = nodes["WGD"].coord(nodes)
    c2 = nodes["TDWW"].coord(nodes)
    print(c1, c2)


star1(data)
star2(data2)
