r"""
Problem: Valid Palindrome
Topic: two-pointers
Difficulty: easy
Link: https://leetcode.com/problems/valid-palindrome/
Date: 2026-12-02
Hints used: no
Time: O(n)
Space: O(1)

Approach
--------
Put one pointer at each end of the string. Move each pointer inward until it
lands on an alphanumeric character (skipping spaces and punctuation), then
compare the two characters case-insensitively. If they differ, it is not a
palindrome; if the pointers cross without a mismatch, it is. Each character is
visited at most once, so it is O(n) time, and no extra string is built, so
O(1) space.

Notes
-----
- Pattern: opposite-ends two pointers (same family as Reverse String and
  Two Sum II).
- Gotcha: use isalnum(), not isalpha(). Digits count, so "0P" is False.
- Gotcha: guard the inner skip loops with left < right, otherwise the pointers
  can run past each other on strings like ".,".
- Shortcut `t = [c.lower() for c in s if c.isalnum()]; t == t[::-1]` is correct
  but O(n) space. The two-pointer version is the one to write in an interview.
"""


def valid_palindrome(s: str) -> bool:
    left, right = 0, len(s) - 1

    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1

        if s[left].lower() != s[right].lower():
            return False

        left += 1
        right -= 1

    return True


def test_examples():
    # pytest runs every function named test_*.
    assert valid_palindrome("A man, a plan, a canal: Panama") is True
    assert valid_palindrome("race a car") is False
    assert valid_palindrome(" ") is True


def test_edge_cases():
    assert valid_palindrome("") is True            # empty string
    assert valid_palindrome("a") is True           # single character
    assert valid_palindrome(".,") is True          # no alphanumerics at all
    assert valid_palindrome("0P") is False         # digits count, case-insensitive
    assert valid_palindrome("ab_a") is True        # underscore is skipped
    assert valid_palindrome("aA") is True          # case-insensitive match
    assert valid_palindrome("12321") is True       # numeric palindrome
    assert valid_palindrome("ab") is False         # simple mismatch