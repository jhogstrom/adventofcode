import logging
from collections import defaultdict, deque  # noqa E401

from reader import get_data, set_logging, timeit

runtest = False
stardate = "11"
year = "2025"

set_logging(runtest)
data = get_data(stardate, year, runtest)
data2 = data[:]


class Node:
    def __init__(self, name):
        self.name = name
        self.children = []
        self.parents = []

    def __repr__(self):
        return f"Node({self.name})"

    def add_child(self, child: 'Node'):
        self.children.append(child)
        child.parents.append(self)


def parse_data(data):
    nodes = {}
    for line in data:
        parts = line.split(" ")
        node_name = parts[0][:-1]
        child_names = parts[1:]

        node = nodes.get(node_name) or Node(node_name)
        nodes[node_name] = node

        for child_name in child_names:
            c = nodes.get(child_name) or Node(child_name)
            nodes[child_name] = c
            node.add_child(c)

    for node in nodes.values():
        logging.debug(f"Node: {node.name}, Children: {[child.name for child in node.children]} Parents: {[parent.name for parent in node.parents]}")
    return nodes

@timeit
def star1(data):
    logging.debug("running star 1")
    nodes = parse_data(data)

    start = nodes["you"]
    found = 0
    q = deque()
    q.append((start, 0))
    while q:
        current, depth = q.popleft()
        logging.debug(f"Visiting: {current.name}, depth: {depth}")
        if current.name == "out":
            logging.debug(f"Found 'out' at depth: {depth}")
            found += 1
        for child in current.children:
            q.append((child, depth + 1))

    logging.info(f"Total 'out' found: {found}")


@timeit
def star2(data):
    logging.debug("running star 2")
    if runtest:
        data = get_data(stardate, year, runtest, 2)
    nodes = parse_data(data)
    start = nodes["svr"]
    found = 0
    q = deque()
    q.append((start, 0, []))
    step = 0
    while q:
        step += 1
        current, depth, parents = q.popleft()
        # logging.info(f"Visiting: {current.name}, depth: {depth}, parents: {parents}")
        if current.name == "out":
            logging.info(f"Found 'out' at depth: {depth}")
            if "dac" in parents and "fft" in parents:
                found += 1
        for child in current.children:
            if child.name not in parents:
                q.append((child, depth + 1, parents + [current.name]))
        if step % 1000 == 0:
            logging.info(f"Step: {step}, Queue Size: {len(q)}")

    logging.info(f"Total 'out' found: {found}")


star1(data)
star2(data2)
