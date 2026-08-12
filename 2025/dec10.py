import itertools
import logging
from collections import defaultdict, deque
import re  # noqa E401

from reader import get_data, set_logging, timeit

runtest = True
stardate = "10"
year = "2025"

set_logging(runtest)
data = get_data(stardate, year, runtest)
data2 = data[:]


@timeit
def star1(data):
    logging.debug("running star 1")
    for line in data:
        parts = line.split(" ")
        lights = parts[0][1:-1]
        buttons = parts[1:-1]
        target = 0
        mask = 0
        for i, c in enumerate(lights[::-1]):
            if c == "#":
                target += 2**i
            mask += 2**i
        print(f"lights: {lights}, wirings: {buttons}, target: {target:b}, mask: {mask:b}")

        masks = []
        for button in buttons:
            b = map(int, button[1:-1].split(","))
            wire_mask = 0
            for light in b:
                wire_mask += 2**light
            masks.append(wire_mask)
        print(f"masks: {[f'{buttons[i]}-{m}: {m:b}' for i, m in enumerate(masks)]}")
        combinations = []
        for r in range(1, len(masks)):
            combinations.extend(itertools.combinations(masks, r))

        logging.debug(f"total combinations to try: {len(combinations)}")
        for combo in combinations:
            combo_mask = 0
            s = ""
            for m in combo:
                combo_mask ^= m
                s += f"{m:b}, "
            if (combo_mask & mask) == target:
                print(f"found combination: {s}, buttons: {len(combo)}")
        # break



@timeit
def star2(data):
    logging.debug("running star 2")


star1(data)
star2(data2)
