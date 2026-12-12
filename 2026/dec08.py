import logging
from collections import defaultdict, deque
from typing import Tuple  # noqa E401

from reader import get_data, set_logging, timeit

runtest = True
stardate = "08"
year = "2026"

set_logging(runtest)
data = get_data(stardate, year, runtest)
data2 = data[:]


def parse(s: str) -> Tuple[str, int, int]:
    seed = s[0].split()[-1]
    start = int(s[1].split()[-1])
    length = int(s[2].split()[-1])
    return seed, start, length
    

@timeit
def star1(data):
    logging.debug("running star 1")
    seed, start, length = parse(data)
    print(seed, start, length)
    s = seed[:]
    print(s)
    n = 0
    while len(s) < start + length:
        s = s + s[n:n+n+1][::-1]
        n += 1
        # print(s)

    result = s[start-1:start+length-1]
    assert len(result) == length
    print(result)



@timeit
def star2(data):
    logging.debug("running star 2")
    seed, start, length = parse(data)
    print(seed, start, length)
    start += 100_000_000_000_000
    s = seed[:]
    print(s)
    stack = []
    n = 0
    while len(s) < start + length:
        s = s + s[n:n+n+1][::-1]
        n += 1
        # print(s)
        result = s[n-1:n+length-1]
        print(result)
        if len(result) == length:
            if result in stack:
                print("\r\n".join(stack))
                print(len(stack))
                p = stack.index(result)
                print(f"==\r\n"
                    f"{stack[0]} - 0\r\n"
                    f"{stack[p]} - {p}\r\n"
                    f"{result} - {len(stack)}\r\n")
                if "ee" in result:
                    break
            stack.append(result)

        if n > 1000:
            break


star1(data)
star2(data2)
