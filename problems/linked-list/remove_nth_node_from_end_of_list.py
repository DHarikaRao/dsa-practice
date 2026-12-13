r"""
Problem: Remove Nth Node From End of List
Topic: linked-list
Difficulty: medium
Link: https://leetcode.com/problems/remove-nth-node-from-end-of-list/
Date: 2026-12-12
Hints used: yes 
Time: O(L), where L is the length of the list
Space: O(1)

Approach
--------
I put a dummy node in front of the head and start two pointers, fast and slow,
on it. First I move fast forward n steps, so fast and slow are n nodes apart.
Then I move both one step at a time until fast is on the last node. At that
moment slow is on the node just before the one to delete, so I skip over it with
slow.next = slow.next.next. The answer is dummy.next.

Notes
-----
Pattern: two pointers with a fixed gap, plus a dummy head node.
The dummy node matters when the node to remove is the head itself: slow then
stays on the dummy, and the code is the same as for any other node, with no
special case.
It is one pass because I never count the list length first.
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


def to_list(head):
    """Turn a linked list back into a Python list."""
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


def remove_nth_from_end(head, n):
    dummy = ListNode(0, head)
    fast = slow = dummy

    for _ in range(n):          # open a gap of n nodes
        fast = fast.next

    while fast.next:            # move both until fast is on the last node
        fast = fast.next
        slow = slow.next

    slow.next = slow.next.next  # skip the node to delete
    return dummy.next


def test_examples():
    assert to_list(remove_nth_from_end(build([1, 2, 3, 4, 5]), 2)) == [1, 2, 3, 5]
    assert to_list(remove_nth_from_end(build([1]), 1)) == []
    assert to_list(remove_nth_from_end(build([1, 2]), 1)) == [1]


def test_single_node():
    assert remove_nth_from_end(build([9]), 1) is None


def test_remove_the_head():
    assert to_list(remove_nth_from_end(build([1, 2, 3]), 3)) == [2, 3]


def test_remove_the_last_node():
    assert to_list(remove_nth_from_end(build([1, 2, 3]), 1)) == [1, 2]


def test_two_nodes():
    assert to_list(remove_nth_from_end(build([1, 2]), 2)) == [2]


def test_remove_from_the_middle():
    assert to_list(remove_nth_from_end(build([10, 20, 30, 40, 50, 60]), 4)) == [10, 20, 40, 50, 60]


def test_every_length_and_every_n():
    for length in range(1, 9):
        values = list(range(length))
        for n in range(1, length + 1):
            expected = values[:length - n] + values[length - n + 1:]
            assert to_list(remove_nth_from_end(build(values), n)) == expected