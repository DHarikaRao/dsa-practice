r"""
Problem: Merge Two Sorted Lists
Topic: linked-list
Difficulty: easy
Link: https://leetcode.com/problems/merge-two-sorted-lists/
Date: 2026-12-12
Hints used: yes 
Time: O(n + m)
Space: O(1)

Approach
--------
I start with a dummy node and a tail pointer that always points at the end of
the merged list. While both lists still have nodes, I compare their heads,
attach the smaller one to the tail, and move that list forward. When one list
runs out, I attach the rest of the other list in one step, because it is
already sorted. The merged list is dummy.next.

Notes
-----
Pattern: dummy head + tail pointer (avoids a special case for the first node).
It reuses the existing nodes and only changes their next pointers, so no new
nodes are created and the extra space is O(1).
Using <= when the values are equal takes list1's node first, which keeps the
merge stable.
Alternative: a recursive version is shorter, but it uses O(n + m) stack space.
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


def merge_two_lists(list1, list2):
    dummy = ListNode()
    tail = dummy

    while list1 and list2:
        if list1.val <= list2.val:
            tail.next = list1
            list1 = list1.next
        else:
            tail.next = list2
            list2 = list2.next
        tail = tail.next

    tail.next = list1 or list2  # attach whatever is left
    return dummy.next


def test_examples():
    assert to_list(merge_two_lists(build([1, 2, 4]), build([1, 3, 4]))) == [1, 1, 2, 3, 4, 4]
    assert to_list(merge_two_lists(build([]), build([0]))) == [0]


def test_both_empty():
    assert merge_two_lists(None, None) is None


def test_one_list_empty():
    assert to_list(merge_two_lists(build([1, 2, 3]), None)) == [1, 2, 3]
    assert to_list(merge_two_lists(None, build([4, 5]))) == [4, 5]


def test_all_of_one_list_smaller():
    assert to_list(merge_two_lists(build([1, 2, 3]), build([7, 8, 9]))) == [1, 2, 3, 7, 8, 9]
    assert to_list(merge_two_lists(build([7, 8, 9]), build([1, 2, 3]))) == [1, 2, 3, 7, 8, 9]


def test_different_lengths():
    assert to_list(merge_two_lists(build([5]), build([1, 2, 3, 4, 6, 7]))) == [1, 2, 3, 4, 5, 6, 7]


def test_duplicates_and_negatives():
    assert to_list(merge_two_lists(build([-3, -1, 0]), build([-3, 0, 0]))) == [-3, -3, -1, 0, 0, 0]


def test_reuses_the_existing_nodes():
    a = build([1, 3])
    b = build([2])
    original_ids = {id(a), id(a.next), id(b)}
    merged = merge_two_lists(a, b)
    merged_ids = set()
    while merged:
        merged_ids.add(id(merged))
        merged = merged.next
    assert merged_ids == original_ids