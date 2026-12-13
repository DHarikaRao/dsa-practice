r"""
Problem: Reorder List
Topic: linked-list
Difficulty: medium
Link: https://leetcode.com/problems/reorder-list/
Date: 2026-12-13
Hints used: yes 
Time: O(n)
Space: O(1)

Approach
--------
The new order takes one node from the front, then one from the back, and so on,
so I split the list into two halves and weave them together. Step 1: find the
middle with slow and fast pointers and cut the list there. Step 2: reverse the
second half, so its nodes come out in back-to-front order. Step 3: merge the two
halves by alternating one node from each, rewiring the next pointers in place.

Notes
-----
Pattern: this problem combines three earlier ones (find the middle with fast and
slow pointers, Reverse Linked List, and a merge of two lists).
Starting with fast = head.next makes the first half the same length or one node
longer than the second half, which is what the weave needs for odd lengths.
Forgetting slow.next = None leaves the first half still pointing into the
reversed half and creates a cycle.
In the merge, save both next pointers before changing any link.
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def build(values):
    """Make a linked list from a Python list and return its head."""
    dummy = ListNode()
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def to_list(head, limit=1_000_000):
    """Turn a linked list back into a Python list (stops if there is a cycle)."""
    out = []
    while head:
        out.append(head.val)
        assert len(out) <= limit, "the list has a cycle"
        head = head.next
    return out


def reorder_list(head):
    if not head or not head.next:
        return

    # 1. find the middle and cut the list into two halves
    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    second = slow.next
    slow.next = None

    # 2. reverse the second half
    prev = None
    while second:
        nxt = second.next
        second.next = prev
        prev = second
        second = nxt
    second = prev

    # 3. weave the halves together
    first = head
    while second:
        tmp1, tmp2 = first.next, second.next
        first.next = second
        second.next = tmp1
        first, second = tmp1, tmp2


def expected_order(values):
    """The reordered values, built with plain Python for comparison."""
    out, left, right = [], 0, len(values) - 1
    while left <= right:
        out.append(values[left])
        if left != right:
            out.append(values[right])
        left += 1
        right -= 1
    return out


def run(values):
    head = build(values)
    reorder_list(head)
    return to_list(head)


def test_examples():
    assert run([1, 2, 3, 4]) == [1, 4, 2, 3]
    assert run([1, 2, 3, 4, 5]) == [1, 5, 2, 4, 3]


def test_one_node():
    assert run([7]) == [7]


def test_two_nodes():
    assert run([1, 2]) == [1, 2]


def test_odd_and_even_lengths():
    assert run([1, 2, 3]) == [1, 3, 2]
    assert run([1, 2, 3, 4, 5, 6]) == [1, 6, 2, 5, 3, 4]
    assert run([1, 2, 3, 4, 5, 6, 7]) == [1, 7, 2, 6, 3, 5, 4]


def test_every_length():
    for length in range(1, 16):
        values = list(range(length))
        assert run(values) == expected_order(values)


def test_long_list():
    values = list(range(50000))
    assert run(values) == expected_order(values)


def test_head_object_stays_the_same():
    head = build([1, 2, 3, 4])
    reorder_list(head)
    assert head.val == 1


def test_keeps_the_same_nodes():
    head = build([1, 2, 3, 4, 5])
    before, node = set(), head
    while node:
        before.add(id(node))
        node = node.next
    reorder_list(head)
    after, node = set(), head
    while node:
        after.add(id(node))
        node = node.next
    assert before == after