r"""
Problem: Clone Graph
Topic: graphs
Difficulty: medium
Link: https://leetcode.com/problems/clone-graph/
Date: 2026-12-18
Hints used: yes 
Time: O(nodes + edges)
Space: O(nodes)

Approach
--------
I keep a dictionary from each original node to its copy. I walk the graph with
BFS. The first time I see a node, I create its copy and queue it. For every
neighbour, I make sure a copy exists, then link it to the copy of the current
node.

Notes
-----
Pattern: graph traversal with a visited map (original -> copy).
The map handles cycles, because a node already in it is never copied again.
The map also gives the copy of any node in O(1).
BFS avoids recursion depth problems.
"""
from collections import deque


class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


def build(adjacency):
    """Build a graph from an adjacency list; entry i is node i + 1."""
    if not adjacency:
        return None
    nodes = [Node(i + 1) for i in range(len(adjacency))]
    for i, neighbours in enumerate(adjacency):
        nodes[i].neighbors = [nodes[v - 1] for v in neighbours]
    return nodes[0]


def to_adjacency(node):
    """Turn a graph back into an adjacency list, ordered by node value."""
    if node is None:
        return []
    seen = {node.val: node}
    queue = deque([node])
    while queue:
        cur = queue.popleft()
        for nb in cur.neighbors:
            if nb.val not in seen:
                seen[nb.val] = nb
                queue.append(nb)
    return [[nb.val for nb in seen[v].neighbors] for v in sorted(seen)]


def all_nodes(node):
    """Return the set of node objects reachable from node."""
    if node is None:
        return set()
    seen = {node}
    queue = deque([node])
    while queue:
        cur = queue.popleft()
        for nb in cur.neighbors:
            if nb not in seen:
                seen.add(nb)
                queue.append(nb)
    return seen


def clone_graph(node):
    if node is None:
        return None
    copies = {node: Node(node.val)}
    queue = deque([node])
    while queue:
        cur = queue.popleft()
        for nb in cur.neighbors:
            if nb not in copies:
                copies[nb] = Node(nb.val)
                queue.append(nb)
            copies[cur].neighbors.append(copies[nb])
    return copies[node]


def test_example():
    adjacency = [[2, 4], [1, 3], [2, 4], [1, 3]]
    assert to_adjacency(clone_graph(build(adjacency))) == adjacency


def test_no_shared_nodes():
    original = build([[2, 4], [1, 3], [2, 4], [1, 3]])
    copy = clone_graph(original)
    assert all_nodes(original).isdisjoint(all_nodes(copy))


def test_single_node():
    original = build([[]])
    copy = clone_graph(original)
    assert copy is not original
    assert to_adjacency(copy) == [[]]


def test_empty_graph():
    assert clone_graph(None) is None


def test_cycle():
    adjacency = [[2, 3], [1, 3], [1, 2]]
    assert to_adjacency(clone_graph(build(adjacency))) == adjacency