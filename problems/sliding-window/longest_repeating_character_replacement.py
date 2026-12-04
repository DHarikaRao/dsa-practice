r"""
Problem: Longest Repeating Character Replacement
Topic: sliding-window
Difficulty: medium
Link: https://leetcode.com/problems/longest-repeating-character-replacement/
Date: 2026-12-04
Hints used: yes
Time: O(n)
Space: O(1)

Approach
--------
I use a sliding window over the string and count the letters inside it. A window
is valid if its length minus the count of its most frequent letter is at most k,
because those other letters are the ones I would have to replace. I move the
right end forward one letter at a time, and when the window becomes invalid I
move the left end forward by one. The answer is the largest window length I saw.

Notes
-----
The brute force checks every substring and counts its letters, which is O(n^2)
or worse. With the window, each letter is added once and removed at most once.
The space is O(1) because there are only 26 uppercase letters.
I never decrease max_freq when the window shrinks. That is fine, because the
answer can only get bigger if a letter's count beats the old maximum, so a stale
maximum cannot make me report a window that is too big.
I looked at the solution for this one, so I will redo it from scratch on the
revision day.
Pattern to remember: a sliding window where the window is valid if
(length - most frequent count) <= k.
"""


def longest_repeating_character_replacement(s, k):
    counts = {}
    left = 0
    max_freq = 0  # highest count of one letter seen in any window so far
    best = 0
    for right, ch in enumerate(s):
        counts[ch] = counts.get(ch, 0) + 1
        max_freq = max(max_freq, counts[ch])
        if (right - left + 1) - max_freq > k:  # more than k letters to replace
            counts[s[left]] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


def test_examples():
    assert longest_repeating_character_replacement("AABABBA", 1) == 4
    assert longest_repeating_character_replacement("ABAB", 2) == 4


def test_edge_cases():
    f = longest_repeating_character_replacement
    assert f("AABBB", 0) == 3       # k = 0: longest run of one letter
    assert f("ABC", 5) == 3         # k is bigger than the string: whole string
    assert f("A", 0) == 1           # a single character
    assert f("AAAA", 2) == 4        # already all the same letter
    assert f("ABCDE", 1) == 2       # one replacement joins two letters
    assert f("AAABBB", 2) == 5      # replace two B's: AAAAA