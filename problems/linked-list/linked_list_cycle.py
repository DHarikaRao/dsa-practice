r"""
Problem: Linked List Cycle
Topic: linked-list
Difficulty: easy
Link: https://leetcode.com/problems/linked-list-cycle/
Date: 2026-12-12
Hints used: no
Time: O(n)
Space: O(1)

Approach
--------
I use two pointers that start at the head: slow moves one node per step and
fast moves two. If the list has no cycle, fast reaches the end (None) and I
return False. If there is a cycle, both pointers end up inside it, and each
step fast gains one node on slow, so the gap shrinks by one every step and they
must land on the same node. When slow is fast, I return True.

Notes
-----
Pattern: fast and slow pointers (Floyd's cycle detection). The same idea finds
the middle of a list and the start of a cycle (Linked List Cycle II).
Compare nodes with `is`, not `==` on the values, because different nodes can
hold the same value.
The loop condition has to check both `fast` and `fast.next`, or fast.next.next
crashes at the end of a list with an odd number of nodes.
Alternative: store visited nodes in a set. It is simpler but uses O(n) space.
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def build_with_cycle(values, cycle_to=None):
    """Build a linked list from values. The last node points back to the
    node at index cycle_to, or to None if cycle_to is None."""
    nodes = [ListNode(v) for v in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if nodes and cycle_to is not None:
        nodes[-1].next = nodes[cycle_to]
    return nodes[0] if nodes else None


def has_cycle(head):
    slow = fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True

    return False


def has_cycle_with_set(head):
    seen = set()
    while head:
        if id(head) in seen:
            return True
        seen.add(id(head))
        head = head.next
    return False


def test_examples():
    assert has_cycle(build_with_cycle([3, 2, 0, -4], 1)) is True
    assert has_cycle(build_with_cycle([1, 2], None)) is False


def test_empty_list():
    assert has_cycle(None) is False


def test_single_node_no_cycle():
    assert has_cycle(build_with_cycle([1], None)) is False


def test_single_node_pointing_to_itself():
    assert has_cycle(build_with_cycle([1], 0)) is True


def test_cycle_back_to_head():
    assert has_cycle(build_with_cycle([1, 2, 3, 4], 0)) is True


def test_last_node_points_to_itself():
    assert has_cycle(build_with_cycle([1, 2, 3], 2)) is True


def test_two_nodes_with_cycle():
    assert has_cycle(build_with_cycle([1, 2], 0)) is True
    assert has_cycle(build_with_cycle([1, 2], 1)) is True


def test_same_values_do_not_make_a_cycle():
    assert has_cycle(build_with_cycle([5, 5, 5, 5], None)) is False


def test_long_lists():
    values = list(range(10000))
    assert has_cycle(build_with_cycle(values, None)) is False
    assert has_cycle(build_with_cycle(values, 5000)) is True


def test_matches_the_set_version_for_every_cycle_position():
    values = list(range(8))
    for cycle_to in [None] + list(range(8)):
        head = build_with_cycle(values, cycle_to)
        assert has_cycle(head) == has_cycle_with_set(head) == (cycle_to is not None)