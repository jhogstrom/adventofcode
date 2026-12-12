import logging
from collections import defaultdict, deque
from typing import List  # noqa E401

from reader import get_data, set_logging, timeit

runtest = not True
stardate = "11"
year = "2026"

set_logging(runtest)
data = get_data(stardate, year, runtest)
data2 = data[:]

class CPU:
    def __init__(self, acc: int=2026):
        self.org = acc
        self.acc = acc

    def parse(self, data: List[str]):
        for _ in data:
            self.parseline(_)

        print(f"{self.org} -> {self.acc}")

    def getacc(self):
        return self.acc

    def add(self, v1: int, v2: int) -> int:
        return v1 + v2

    def sub(self, v1: int, v2: int) -> int:
        return v1 - v2

    def istrue(self, v: int) -> bool:
        return True

    def gt(self, v: int) -> bool:
        return self.acc > v

    def lt(self, v: int) -> bool:
        return self.acc < v

    def parseline(self, line: str):
        p = line.split()
        v1 = self.acc if p[2] == "acc" else int(p[2])
        op = self.add if p[3] == "+" else self.sub
        v2 = self.acc if p[4] == "acc" else int(p[4])
        if len(p) < 6:
            comp = self.istrue
            v = 0 #  Never used
        else:
            comp = self.gt if p[7] == ">" else self.lt
            v = int(p[8])
        if comp(v):
            self.acc = op(v1, v2)





@timeit
def star1(data):
    logging.debug("running star 1")
    CPU(2026).parse(data)


@timeit
def star2(data):
    logging.debug("running star 2")


star1(data)
star2(data2)
