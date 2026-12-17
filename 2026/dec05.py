import itertools
import logging
import re
from collections import defaultdict, deque
from typing import List  # noqa E401

from reader import get_data, set_logging, timeit

runtest = False
stardate = "05"
year = "2026"

set_logging(runtest)
data = get_data(stardate, year, runtest)
data2 = data[:]


def add(m, s: str) -> str:
    # print(f"Matching {s} -> {m.re.pattern} -- {m.group(1)}")
    return str(int(s + m.group(1)))


def mul(m, s: str) -> str:
    # print(f"Matching {s} -> {m.re.pattern} -- {m.group(1)}")
    return str(int(s) * int(m.group(1)))


def div(m, s: str) -> str:
    # print(f"Matching {s} -> {m.re.pattern} -- {m.group(1)}")
    return str(int(s) // int(m.group(1)))


def replace(m, s: str) -> str:
    # print(f"Matching {s} -> {m.re.pattern} -- {m.group(1)}->{m.group(2)}")
    return s.replace(m.group(1), m.group(2))


def octal(m, s: str) -> str:
    # print(f"Matching {s} -> {m.re.pattern}")
    return str(oct(int(s)))[2:]


def bksp(m, s: str) -> str:
    # print(f"Matching {s} -> {m.re.pattern}")
    return s[:-1] or "0"

ops = {
    re.compile(r"\[(\d)\]"): add,
    re.compile(r"\[\*(\d)\]"): mul,
    re.compile(r"\[\/(\d)\]"): div,
    re.compile(r"\[(\d)->(\d)\]"): replace,
    re.compile(r"\[oct\]"): octal,
    re.compile(r"\[bksp\]"): bksp,
}

def parse(tokens: List[str]) -> str:
    s = "0"
    matches = []
    for t in tokens:
        for op, fn in ops.items():
            m = op.search(t)
            if m is None:
                continue
            s = fn(m, s)
            matches.append(t)

    return int(s), matches


@timeit
def star1(data: List[str]):
    tokens = data[0].split(" ")
    all_combos = list(itertools.product(tokens, repeat=1)) \
                     + list(itertools.product(tokens, repeat=2)) \
                     + list(itertools.product(tokens, repeat=3))

    result = {0}
    for _ in all_combos:
        s, m = parse(_)
        if s not in result:
            result.add(s)

    print(sum(result))


@timeit
def star2(data):
    logging.debug("running star 2")
    tokens = data[0].split(" ")
    seen = set("0")
    queue = deque(["0"])
    while queue:
        start = queue.pop()
        for t in tokens:
            for op, fn in ops.items():
                m = op.search(t)
                if m is None:
                    continue
                s = fn(m, start)
                if len(s) > 4:
                    continue
                if s not in seen:
                    seen.add(s)
                    queue.append(s)

    print(sum([int(_) for _ in seen]))


star1(data)
star2(data2)
