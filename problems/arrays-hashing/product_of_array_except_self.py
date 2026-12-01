r"""
Problem: Product of Array Except Self
Topic: arrays-hashing
Difficulty: medium
Link: https://leetcode.com/problems/product-of-array-except-self/
Date: 2026-12-01
Hints used: yes
Time: O(n)
Space: O(1) extra (the output list is not counted)

Approach
--------
The answer at index i is the product of everything to the left of i times the
product of everything to the right of i. In the first pass I go left to right
and store in answer[i] the product of all numbers before i. In the second pass I
go right to left with a running product of the numbers after i and multiply it
into answer[i]. No division is needed, so zeros are not a problem.

Notes
-----
Dividing the total product by nums[i] fails when there is a zero, and the
problem does not allow it anyway. The simple version with two extra lists
(prefix and suffix) uses O(n) space. Reusing the answer list for the prefix
products and one variable for the suffix brings the extra space down to O(1).
One zero makes every answer 0 except the one at the zero. Two zeros make every
answer 0.
I looked at the solution for this one, so I will redo it from scratch on the
revision day.
Pattern to remember: "everything except me" usually means prefix and suffix
passes.
"""


def product_of_array_except_self(nums):
    n = len(nums)
    answer = [1] * n

    prefix = 1
    for i in range(n):
        answer[i] = prefix      # product of everything before i
        prefix *= nums[i]

    suffix = 1
    for i in range(n - 1, -1, -1):
        answer[i] *= suffix     # times the product of everything after i
        suffix *= nums[i]

    return answer


def test_examples():
    assert product_of_array_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert product_of_array_except_self([1, 0, 3]) == [0, 3, 0]


def test_edge_cases():
    assert product_of_array_except_self([1, 0, 3, 4]) == [0, 12, 0, 0]       # one zero
    assert product_of_array_except_self([0, 0, 3]) == [0, 0, 0]              # two zeros
    assert product_of_array_except_self([-1, 2, -3, 4]) == [-24, 12, -8, 6]  # negative numbers
    assert product_of_array_except_self([2, 3]) == [3, 2]                    # two numbers