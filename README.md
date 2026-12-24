# DSA Practice

![tests](https://github.com/DHarikaRao/dsa-practice/actions/workflows/ci.yml/badge.svg)

Daily data structures and algorithms practice in Python. Every solution is a small file with its own tests, a note on the approach, its time and space complexity, and an honest record of whether I needed hints.

## How I practice

1. **Think for 20 minutes before looking at anything.** Write the brute force first, then improve it.
2. **If I am stuck, read one hint, not the solution.** If I read the solution, I mark `Hints used: yes` and re-implement it from scratch the next day without looking.
3. **Write tests before declaring it solved:** the examples from the problem plus at least two edge cases I thought of.
4. **State the time and space complexity** and the pattern (two pointers, sliding window, BFS, ...) in the file header.
5. **Revisit** every problem marked with hints after three days.

The progress table below is generated from the file headers, so it cannot drift from the code.

## Progress

<!-- PROGRESS:START -->
**Solved: 50** (easy 14, medium 36, hard 0). Solved without hints: 17 of 50.

| Topic | Solved |
|---|---|
| arrays-hashing | 7 |
| binary-search | 5 |
| dp | 5 |
| graphs | 6 |
| greedy | 1 |
| heap | 2 |
| intervals | 2 |
| linked-list | 6 |
| sliding-window | 2 |
| stack | 3 |
| trees | 7 |
| two-pointers | 4 |

| Date | Problem | Topic | Difficulty | Time | Space | Hints used |
|---|---|---|---|---|---|---|
| 2026-12-24 | [Task Scheduler](problems/heap/task_scheduler.py) | heap | medium | O(n) for the formula, O(n log 26) for the heap simulation | O(1) (at most 26 letters) | yes |
| 2026-12-24 | [Kth Largest Element in an Array](problems/heap/kth_largest_element_in_an_array.py) | heap | medium | O(n log k) | O(k) | yes |
| 2026-12-23 | [Merge Intervals](problems/intervals/merge_intervals.py) | intervals | medium | O(n log n) | O(n) for the result (plus the sort) | yes |
| 2026-12-23 | [Jump Game](problems/greedy/jump_game.py) | greedy | medium | O(n) | O(1) | no |
| 2026-12-23 | [Insert Interval](problems/intervals/insert_interval.py) | intervals | medium | O(n) | O(n) for the result | no |
| 2026-12-22 | [Word Break](problems/dp/word_break.py) | dp | medium | O(len(s) * max_word_length) substring checks, at most O(len(s)^2) | O(len(s)) | yes |
| 2026-12-22 | [Longest Increasing Subsequence](problems/dp/longest_increasing_subsequence.py) | dp | medium | O(n log n) for the main version, O(n^2) for the DP version | O(n) | yes |
| 2026-12-21 | [House Robber](problems/dp/house_robber.py) | dp | medium | O(n) | O(1) | no |
| 2026-12-21 | [Coin Change](problems/dp/coin_change.py) | dp | medium | O(amount * number of coins) | O(amount) | no |
| 2026-12-21 | [Climbing Stairs](problems/dp/climbing_stairs.py) | dp | easy | O(n) | O(1) | no |
| 2026-12-19 | [Pacific Atlantic Water Flow](problems/graphs/pacific_atlantic_water_flow.py) | graphs | medium | O(rows * cols) | O(rows * cols) | yes |
| 2026-12-18 | [Course Schedule](problems/graphs/course_schedule.py) | graphs | medium | O(courses + prerequisites) | O(courses + prerequisites) | yes |
| 2026-12-18 | [Clone Graph](problems/graphs/clone_graph.py) | graphs | medium | O(nodes + edges) | O(nodes) | yes |
| 2026-12-17 | [Rotting Oranges](problems/graphs/rotting_oranges.py) | graphs | medium | O(rows * cols) | O(rows * cols) | yes |
| 2026-12-17 | [Number of Islands](problems/graphs/number_of_islands.py) | graphs | medium | O(rows * cols) | O(rows * cols) | no |
| 2026-12-17 | [Max Area of Island](problems/graphs/max_area_of_island.py) | graphs | medium | O(rows * cols) | O(rows * cols) | no |
| 2026-12-17 | [Lowest Common Ancestor of a BST](problems/trees/lowest_common_ancestor_of_a_bst.py) | trees | medium | O(h) | O(1) | yes |
| 2026-12-17 | [Kth Smallest Element in a BST](problems/trees/kth_smallest_element_in_a_bst.py) | trees | medium | O(h + k) | O(h) | no |
| 2026-12-14 | [Validate Binary Search Tree](problems/trees/validate_binary_search_tree.py) | trees | medium | O(n) | O(h), where h is the height of the tree | yes |
| 2026-12-14 | [Same Tree](problems/trees/same_tree.py) | trees | easy | O(n) | O(h), where h is the height of the tree (recursion stack) | no |
| 2026-12-14 | [Maximum Depth of Binary Tree](problems/trees/maximum_depth_of_binary_tree.py) | trees | easy | O(n) | O(w), where w is the widest level of the tree | yes |
| 2026-12-14 | [Invert Binary Tree](problems/trees/invert_binary_tree.py) | trees | easy | O(n) | O(h), where h is the height of the tree (recursion stack) | no |
| 2026-12-14 | [Binary Tree Level Order Traversal](problems/trees/binary_tree_level_order_traversal.py) | trees | medium | O(n) | O(n) | yes |
| 2026-12-13 | [Reorder List](problems/linked-list/reorder_list.py) | linked-list | medium | O(n) | O(1) | yes |
| 2026-12-13 | [LRU Cache](problems/linked-list/lru_cache.py) | linked-list | medium | O(1) per get and put | O(capacity) | yes |
| 2026-12-12 | [Reverse Linked List](problems/linked-list/reverse_linked_list.py) | linked-list | easy | O(n) | O(1) iterative, O(n) recursive (call stack) | no |
| 2026-12-12 | [Remove Nth Node From End of List](problems/linked-list/remove_nth_node_from_end_of_list.py) | linked-list | medium | O(L), where L is the length of the list | O(1) | yes |
| 2026-12-12 | [Merge Two Sorted Lists](problems/linked-list/merge_two_sorted_lists.py) | linked-list | easy | O(n + m) | O(1) | yes |
| 2026-12-12 | [Linked List Cycle](problems/linked-list/linked_list_cycle.py) | linked-list | easy | O(n) | O(1) | no |
| 2026-12-10 | [Search in Rotated Sorted Array](problems/binary-search/search_in_rotated_sorted_array.py) | binary-search | medium | O(log n) | O(1) | yes |
| 2026-12-10 | [Search a 2D Matrix](problems/binary-search/search_a_2d_matrix.py) | binary-search | medium | O(log(rows * cols)) | O(1) | yes |
| 2026-12-10 | [Koko Eating Bananas](problems/binary-search/koko_eating_bananas.py) | binary-search | medium | O(n log max(piles)) | O(1) | yes |
| 2026-12-10 | [Find Minimum in Rotated Sorted Array](problems/binary-search/find_minimum_in_rotated_sorted_array.py) | binary-search | medium | O(log n) | O(1) | yes |
| 2026-12-10 | [Binary Search](problems/binary-search/binary_search.py) | binary-search | easy | O(log n) | O(1) | yes |
| 2026-12-08 | [Valid Parentheses](problems/stack/valid_parentheses.py) | stack | easy | O(n) | O(n) | yes |
| 2026-12-08 | [Min Stack](problems/stack/min_stack.py) | stack | medium | O(1) per operation | O(n) | yes |
| 2026-12-08 | [Daily Temperatures](problems/stack/daily_temperatures.py) | stack | medium | O(n) | O(n) | yes |
| 2026-12-04 | [Longest Repeating Character Replacement](problems/sliding-window/longest_repeating_character_replacement.py) | sliding-window | medium | O(n) | O(1) | yes |
| 2026-12-03 | [Longest Substring Without Repeating Characters](problems/sliding-window/longest_substring_without_repeating_characters.py) | sliding-window | medium | O(n) | O(k) | yes |
| 2026-12-03 | [Container With Most Water](problems/two-pointers/container_with_most_water.py) | two-pointers | medium | O(n) | O(1) | yes |
| 2026-12-03 | [Best Time to Buy and Sell Stock](problems/arrays-hashing/best_time_to_buy_and_sell_stock.py) | arrays-hashing | easy | O(n) | O(1) | yes |
| 2026-12-02 | [Valid Palindrome](problems/two-pointers/valid_palindrome.py) | two-pointers | easy | O(n) | O(1) | no |
| 2026-12-02 | [Two Sum II (sorted input)](problems/two-pointers/two_sum_ii_sorted_input.py) | two-pointers | medium | O(n) | O(1) | no |
| 2026-12-02 | [3Sum](problems/two-pointers/p_3sum.py) | two-pointers | medium | O(n^2) | O(1) extra (ignoring the output and the sort) | no |
| 2026-12-01 | [Top K Frequent Elements](problems/arrays-hashing/top_k_frequent_elements.py) | arrays-hashing | medium | O(n) | O(n) | yes |
| 2026-12-01 | [Product of Array Except Self](problems/arrays-hashing/product_of_array_except_self.py) | arrays-hashing | medium | O(n) | O(1) extra (the output list is not counted) | yes |
| 2026-12-01 | [Group Anagrams](problems/arrays-hashing/group_anagrams.py) | arrays-hashing | medium | O(n * k) | O(n * k) | yes |
| 2026-11-30 | [Valid Anagram](problems/arrays-hashing/valid_anagram.py) | arrays-hashing | easy | O(n) | O(k) | no |
| 2026-11-30 | [Two Sum](problems/arrays-hashing/two_sum.py) | arrays-hashing | easy | O(n) | O(n) | yes |
| 2026-11-30 | [Contains Duplicate](problems/arrays-hashing/contains_duplicate.py) | arrays-hashing | easy | O(n) | O(n) | no |
<!-- PROGRESS:END -->

## Quickstart

```bash
git clone https://github.com/DHarikaRao/dsa-practice.git
cd dsa-practice
pip install pytest

# start a problem (creates problems/<topic>/<name>.py from the template)
python tools/new_problem.py "Two Sum" --topic arrays-hashing --difficulty easy \
    --url https://leetcode.com/problems/two-sum/

# solve it, then check it
python -m pytest -q

# refresh the progress table in this README
python tools/update_progress.py
```

Topics: `arrays-hashing`, `two-pointers`, `sliding-window`, `stack`, `binary-search`, `linked-list`, `trees`, `heap`, `graphs`, `backtracking`, `dp`, `greedy`, `intervals`, `strings`, `math`, `other`.

## Structure

```text
├── problems/<topic>/<name>.py   # one solution per file: header, function, tests
├── questions/week1-4.md         # 50 written questions with examples, edge cases and hints
├── templates/solution_template.py
├── tools/new_problem.py         # create a solution file from the template
├── tools/update_progress.py     # rebuild the progress table in this README
├── tests/test_tools.py          # tests for the tools
└── PLAN.md                      # the 4-week study plan
```

## Plan

See [PLAN.md](PLAN.md) for the 4-week schedule: topics by week, suggested problems, a daily routine, and weekly timed sessions.

The questions for each problem are in [questions/](questions/README.md).

## License

MIT. See [LICENSE](LICENSE).
