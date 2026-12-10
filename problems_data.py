"""
Seeded problem list modeled on NeetCode 150.
phase: 0=warmup(days1-3), 1=week1, 2=week2, 3=week3, 4=week4, 5=weeks5-6, 6=weeks7-8(mock)
"""

PROBLEMS = [
    # ── Phase 0: Python Warmup (Days 1-3) ───────────────────────────────────
    {"name": "Two Sum",                          "pattern": "Arrays & Hashing",  "difficulty": "Easy",   "phase": 0, "order": 1,  "url": "https://leetcode.com/problems/two-sum/"},
    {"name": "Valid Anagram",                    "pattern": "Arrays & Hashing",  "difficulty": "Easy",   "phase": 0, "order": 2,  "url": "https://leetcode.com/problems/valid-anagram/"},
    {"name": "Contains Duplicate",               "pattern": "Arrays & Hashing",  "difficulty": "Easy",   "phase": 0, "order": 3,  "url": "https://leetcode.com/problems/contains-duplicate/"},
    {"name": "Reverse Linked List",              "pattern": "Linked List",        "difficulty": "Easy",   "phase": 0, "order": 4,  "url": "https://leetcode.com/problems/reverse-linked-list/"},
    {"name": "Climbing Stairs",                  "pattern": "1D Dynamic Programming", "difficulty": "Easy", "phase": 0, "order": 5, "url": "https://leetcode.com/problems/climbing-stairs/"},
    {"name": "Best Time to Buy and Sell Stock",  "pattern": "Sliding Window",     "difficulty": "Easy",   "phase": 0, "order": 6,  "url": "https://leetcode.com/problems/best-time-to-buy-and-sell-stock/"},

    # ── Phase 1: Week 1 — Arrays/Hashing, Two Pointers, Sliding Window ──────
    # Arrays & Hashing
    {"name": "Group Anagrams",                   "pattern": "Arrays & Hashing",  "difficulty": "Medium", "phase": 1, "order": 1,  "url": "https://leetcode.com/problems/group-anagrams/"},
    {"name": "Top K Frequent Elements",          "pattern": "Arrays & Hashing",  "difficulty": "Medium", "phase": 1, "order": 2,  "url": "https://leetcode.com/problems/top-k-frequent-elements/"},
    {"name": "Product of Array Except Self",     "pattern": "Arrays & Hashing",  "difficulty": "Medium", "phase": 1, "order": 3,  "url": "https://leetcode.com/problems/product-of-array-except-self/"},
    {"name": "Valid Sudoku",                     "pattern": "Arrays & Hashing",  "difficulty": "Medium", "phase": 1, "order": 4,  "url": "https://leetcode.com/problems/valid-sudoku/"},
    {"name": "Encode and Decode Strings",        "pattern": "Arrays & Hashing",  "difficulty": "Medium", "phase": 1, "order": 5,  "url": "https://leetcode.com/problems/encode-and-decode-strings/"},
    {"name": "Longest Consecutive Sequence",     "pattern": "Arrays & Hashing",  "difficulty": "Medium", "phase": 1, "order": 6,  "url": "https://leetcode.com/problems/longest-consecutive-sequence/"},
    # Two Pointers
    {"name": "Valid Palindrome",                 "pattern": "Two Pointers",       "difficulty": "Easy",   "phase": 1, "order": 7,  "url": "https://leetcode.com/problems/valid-palindrome/"},
    {"name": "Two Sum II Input Array Is Sorted", "pattern": "Two Pointers",       "difficulty": "Medium", "phase": 1, "order": 8,  "url": "https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/"},
    {"name": "3Sum",                             "pattern": "Two Pointers",       "difficulty": "Medium", "phase": 1, "order": 9,  "url": "https://leetcode.com/problems/3sum/"},
    {"name": "Container With Most Water",        "pattern": "Two Pointers",       "difficulty": "Medium", "phase": 1, "order": 10, "url": "https://leetcode.com/problems/container-with-most-water/"},
    {"name": "Trapping Rain Water",              "pattern": "Two Pointers",       "difficulty": "Hard",   "phase": 1, "order": 11, "url": "https://leetcode.com/problems/trapping-rain-water/"},
    # Sliding Window
    {"name": "Longest Substring Without Repeating Characters", "pattern": "Sliding Window", "difficulty": "Medium", "phase": 1, "order": 12, "url": "https://leetcode.com/problems/longest-substring-without-repeating-characters/"},
    {"name": "Longest Repeating Character Replacement", "pattern": "Sliding Window", "difficulty": "Medium", "phase": 1, "order": 13, "url": "https://leetcode.com/problems/longest-repeating-character-replacement/"},
    {"name": "Permutation in String",            "pattern": "Sliding Window",     "difficulty": "Medium", "phase": 1, "order": 14, "url": "https://leetcode.com/problems/permutation-in-string/"},
    {"name": "Minimum Window Substring",         "pattern": "Sliding Window",     "difficulty": "Hard",   "phase": 1, "order": 15, "url": "https://leetcode.com/problems/minimum-window-substring/"},
    {"name": "Sliding Window Maximum",           "pattern": "Sliding Window",     "difficulty": "Hard",   "phase": 1, "order": 16, "url": "https://leetcode.com/problems/sliding-window-maximum/"},

    # ── Phase 2: Week 2 — Stack, Binary Search, Linked Lists ─────────────────
    # Stack
    {"name": "Valid Parentheses",                "pattern": "Stack",              "difficulty": "Easy",   "phase": 2, "order": 1,  "url": "https://leetcode.com/problems/valid-parentheses/"},
    {"name": "Min Stack",                        "pattern": "Stack",              "difficulty": "Medium", "phase": 2, "order": 2,  "url": "https://leetcode.com/problems/min-stack/"},
    {"name": "Evaluate Reverse Polish Notation", "pattern": "Stack",              "difficulty": "Medium", "phase": 2, "order": 3,  "url": "https://leetcode.com/problems/evaluate-reverse-polish-notation/"},
    {"name": "Generate Parentheses",             "pattern": "Stack",              "difficulty": "Medium", "phase": 2, "order": 4,  "url": "https://leetcode.com/problems/generate-parentheses/"},
    {"name": "Daily Temperatures",               "pattern": "Stack",              "difficulty": "Medium", "phase": 2, "order": 5,  "url": "https://leetcode.com/problems/daily-temperatures/"},
    {"name": "Car Fleet",                        "pattern": "Stack",              "difficulty": "Medium", "phase": 2, "order": 6,  "url": "https://leetcode.com/problems/car-fleet/"},
    {"name": "Largest Rectangle in Histogram",   "pattern": "Stack",              "difficulty": "Hard",   "phase": 2, "order": 7,  "url": "https://leetcode.com/problems/largest-rectangle-in-histogram/"},
    # Binary Search
    {"name": "Binary Search",                    "pattern": "Binary Search",      "difficulty": "Easy",   "phase": 2, "order": 8,  "url": "https://leetcode.com/problems/binary-search/"},
    {"name": "Search a 2D Matrix",               "pattern": "Binary Search",      "difficulty": "Medium", "phase": 2, "order": 9,  "url": "https://leetcode.com/problems/search-a-2d-matrix/"},
    {"name": "Koko Eating Bananas",              "pattern": "Binary Search",      "difficulty": "Medium", "phase": 2, "order": 10, "url": "https://leetcode.com/problems/koko-eating-bananas/"},
    {"name": "Find Minimum in Rotated Sorted Array", "pattern": "Binary Search",  "difficulty": "Medium", "phase": 2, "order": 11, "url": "https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/"},
    {"name": "Search in Rotated Sorted Array",   "pattern": "Binary Search",      "difficulty": "Medium", "phase": 2, "order": 12, "url": "https://leetcode.com/problems/search-in-rotated-sorted-array/"},
    {"name": "Time Based Key-Value Store",       "pattern": "Binary Search",      "difficulty": "Medium", "phase": 2, "order": 13, "url": "https://leetcode.com/problems/time-based-key-value-store/"},
    {"name": "Median of Two Sorted Arrays",      "pattern": "Binary Search",      "difficulty": "Hard",   "phase": 2, "order": 14, "url": "https://leetcode.com/problems/median-of-two-sorted-arrays/"},
    # Linked List
    {"name": "Merge Two Sorted Lists",           "pattern": "Linked List",        "difficulty": "Easy",   "phase": 2, "order": 15, "url": "https://leetcode.com/problems/merge-two-sorted-lists/"},
    {"name": "Reorder List",                     "pattern": "Linked List",        "difficulty": "Medium", "phase": 2, "order": 16, "url": "https://leetcode.com/problems/reorder-list/"},
    {"name": "Remove Nth Node From End of List", "pattern": "Linked List",        "difficulty": "Medium", "phase": 2, "order": 17, "url": "https://leetcode.com/problems/remove-nth-node-from-end-of-list/"},
    {"name": "Copy List with Random Pointer",    "pattern": "Linked List",        "difficulty": "Medium", "phase": 2, "order": 18, "url": "https://leetcode.com/problems/copy-list-with-random-pointer/"},
    {"name": "Add Two Numbers",                  "pattern": "Linked List",        "difficulty": "Medium", "phase": 2, "order": 19, "url": "https://leetcode.com/problems/add-two-numbers/"},
    {"name": "Linked List Cycle",                "pattern": "Linked List",        "difficulty": "Easy",   "phase": 2, "order": 20, "url": "https://leetcode.com/problems/linked-list-cycle/"},
    {"name": "LRU Cache",                        "pattern": "Linked List",        "difficulty": "Medium", "phase": 2, "order": 21, "url": "https://leetcode.com/problems/lru-cache/"},

    # ── Phase 3: Week 3 — Trees ───────────────────────────────────────────────
    {"name": "Invert Binary Tree",               "pattern": "Trees",              "difficulty": "Easy",   "phase": 3, "order": 1,  "url": "https://leetcode.com/problems/invert-binary-tree/"},
    {"name": "Maximum Depth of Binary Tree",     "pattern": "Trees",              "difficulty": "Easy",   "phase": 3, "order": 2,  "url": "https://leetcode.com/problems/maximum-depth-of-binary-tree/"},
    {"name": "Diameter of Binary Tree",          "pattern": "Trees",              "difficulty": "Easy",   "phase": 3, "order": 3,  "url": "https://leetcode.com/problems/diameter-of-binary-tree/"},
    {"name": "Balanced Binary Tree",             "pattern": "Trees",              "difficulty": "Easy",   "phase": 3, "order": 4,  "url": "https://leetcode.com/problems/balanced-binary-tree/"},
    {"name": "Same Tree",                        "pattern": "Trees",              "difficulty": "Easy",   "phase": 3, "order": 5,  "url": "https://leetcode.com/problems/same-tree/"},
    {"name": "Subtree of Another Tree",          "pattern": "Trees",              "difficulty": "Easy",   "phase": 3, "order": 6,  "url": "https://leetcode.com/problems/subtree-of-another-tree/"},
    {"name": "Lowest Common Ancestor of a BST",  "pattern": "Trees",              "difficulty": "Medium", "phase": 3, "order": 7,  "url": "https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/"},
    {"name": "Binary Tree Level Order Traversal","pattern": "Trees",              "difficulty": "Medium", "phase": 3, "order": 8,  "url": "https://leetcode.com/problems/binary-tree-level-order-traversal/"},
    {"name": "Binary Tree Right Side View",      "pattern": "Trees",              "difficulty": "Medium", "phase": 3, "order": 9,  "url": "https://leetcode.com/problems/binary-tree-right-side-view/"},
    {"name": "Count Good Nodes in Binary Tree",  "pattern": "Trees",              "difficulty": "Medium", "phase": 3, "order": 10, "url": "https://leetcode.com/problems/count-good-nodes-in-binary-tree/"},
    {"name": "Validate Binary Search Tree",      "pattern": "Trees",              "difficulty": "Medium", "phase": 3, "order": 11, "url": "https://leetcode.com/problems/validate-binary-search-tree/"},
    {"name": "Kth Smallest Element in a BST",    "pattern": "Trees",              "difficulty": "Medium", "phase": 3, "order": 12, "url": "https://leetcode.com/problems/kth-smallest-element-in-a-bst/"},
    {"name": "Construct Binary Tree from Preorder and Inorder Traversal", "pattern": "Trees", "difficulty": "Medium", "phase": 3, "order": 13, "url": "https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/"},
    {"name": "Binary Tree Maximum Path Sum",     "pattern": "Trees",              "difficulty": "Hard",   "phase": 3, "order": 14, "url": "https://leetcode.com/problems/binary-tree-maximum-path-sum/"},
    {"name": "Serialize and Deserialize Binary Tree", "pattern": "Trees",         "difficulty": "Hard",   "phase": 3, "order": 15, "url": "https://leetcode.com/problems/serialize-and-deserialize-binary-tree/"},

    # ── Phase 4: Week 4 — Heaps, Backtracking, Tries, Graphs, 1D DP ─────────
    # Heaps / Priority Queue
    {"name": "Kth Largest Element in a Stream",  "pattern": "Heap / Priority Queue", "difficulty": "Easy",   "phase": 4, "order": 1,  "url": "https://leetcode.com/problems/kth-largest-element-in-a-stream/"},
    {"name": "Last Stone Weight",                "pattern": "Heap / Priority Queue", "difficulty": "Easy",   "phase": 4, "order": 2,  "url": "https://leetcode.com/problems/last-stone-weight/"},
    {"name": "K Closest Points to Origin",       "pattern": "Heap / Priority Queue", "difficulty": "Medium", "phase": 4, "order": 3,  "url": "https://leetcode.com/problems/k-closest-points-to-origin/"},
    {"name": "Kth Largest Element in an Array",  "pattern": "Heap / Priority Queue", "difficulty": "Medium", "phase": 4, "order": 4,  "url": "https://leetcode.com/problems/kth-largest-element-in-an-array/"},
    {"name": "Task Scheduler",                   "pattern": "Heap / Priority Queue", "difficulty": "Medium", "phase": 4, "order": 5,  "url": "https://leetcode.com/problems/task-scheduler/"},
    {"name": "Design Twitter",                   "pattern": "Heap / Priority Queue", "difficulty": "Medium", "phase": 4, "order": 6,  "url": "https://leetcode.com/problems/design-twitter/"},
    {"name": "Find Median from Data Stream",     "pattern": "Heap / Priority Queue", "difficulty": "Hard",   "phase": 4, "order": 7,  "url": "https://leetcode.com/problems/find-median-from-data-stream/"},
    # Backtracking
    {"name": "Subsets",                          "pattern": "Backtracking",       "difficulty": "Medium", "phase": 4, "order": 8,  "url": "https://leetcode.com/problems/subsets/"},
    {"name": "Combination Sum",                  "pattern": "Backtracking",       "difficulty": "Medium", "phase": 4, "order": 9,  "url": "https://leetcode.com/problems/combination-sum/"},
    {"name": "Permutations",                     "pattern": "Backtracking",       "difficulty": "Medium", "phase": 4, "order": 10, "url": "https://leetcode.com/problems/permutations/"},
    {"name": "Subsets II",                       "pattern": "Backtracking",       "difficulty": "Medium", "phase": 4, "order": 11, "url": "https://leetcode.com/problems/subsets-ii/"},
    {"name": "Combination Sum II",               "pattern": "Backtracking",       "difficulty": "Medium", "phase": 4, "order": 12, "url": "https://leetcode.com/problems/combination-sum-ii/"},
    {"name": "Word Search",                      "pattern": "Backtracking",       "difficulty": "Medium", "phase": 4, "order": 13, "url": "https://leetcode.com/problems/word-search/"},
    {"name": "Palindrome Partitioning",          "pattern": "Backtracking",       "difficulty": "Medium", "phase": 4, "order": 14, "url": "https://leetcode.com/problems/palindrome-partitioning/"},
    {"name": "Letter Combinations of a Phone Number", "pattern": "Backtracking",  "difficulty": "Medium", "phase": 4, "order": 15, "url": "https://leetcode.com/problems/letter-combinations-of-a-phone-number/"},
    {"name": "N-Queens",                         "pattern": "Backtracking",       "difficulty": "Hard",   "phase": 4, "order": 16, "url": "https://leetcode.com/problems/n-queens/"},
    # Tries
    {"name": "Implement Trie",                   "pattern": "Tries",              "difficulty": "Medium", "phase": 4, "order": 17, "url": "https://leetcode.com/problems/implement-trie-prefix-tree/"},
    {"name": "Design Add and Search Words Data Structure", "pattern": "Tries",    "difficulty": "Medium", "phase": 4, "order": 18, "url": "https://leetcode.com/problems/design-add-and-search-words-data-structure/"},
    {"name": "Word Search II",                   "pattern": "Tries",              "difficulty": "Hard",   "phase": 4, "order": 19, "url": "https://leetcode.com/problems/word-search-ii/"},
    # Graphs
    {"name": "Number of Islands",                "pattern": "Graphs",             "difficulty": "Medium", "phase": 4, "order": 20, "url": "https://leetcode.com/problems/number-of-islands/"},
    {"name": "Clone Graph",                      "pattern": "Graphs",             "difficulty": "Medium", "phase": 4, "order": 21, "url": "https://leetcode.com/problems/clone-graph/"},
    {"name": "Max Area of Island",               "pattern": "Graphs",             "difficulty": "Medium", "phase": 4, "order": 22, "url": "https://leetcode.com/problems/max-area-of-island/"},
    {"name": "Pacific Atlantic Water Flow",      "pattern": "Graphs",             "difficulty": "Medium", "phase": 4, "order": 23, "url": "https://leetcode.com/problems/pacific-atlantic-water-flow/"},
    {"name": "Surrounded Regions",               "pattern": "Graphs",             "difficulty": "Medium", "phase": 4, "order": 24, "url": "https://leetcode.com/problems/surrounded-regions/"},
    {"name": "Rotting Oranges",                  "pattern": "Graphs",             "difficulty": "Medium", "phase": 4, "order": 25, "url": "https://leetcode.com/problems/rotting-oranges/"},
    {"name": "Course Schedule",                  "pattern": "Graphs",             "difficulty": "Medium", "phase": 4, "order": 26, "url": "https://leetcode.com/problems/course-schedule/"},
    {"name": "Course Schedule II",               "pattern": "Graphs",             "difficulty": "Medium", "phase": 4, "order": 27, "url": "https://leetcode.com/problems/course-schedule-ii/"},
    {"name": "Redundant Connection",             "pattern": "Graphs",             "difficulty": "Medium", "phase": 4, "order": 28, "url": "https://leetcode.com/problems/redundant-connection/"},
    {"name": "Number of Connected Components",   "pattern": "Graphs",             "difficulty": "Medium", "phase": 4, "order": 29, "url": "https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/"},
    {"name": "Graph Valid Tree",                 "pattern": "Graphs",             "difficulty": "Medium", "phase": 4, "order": 30, "url": "https://leetcode.com/problems/graph-valid-tree/"},
    {"name": "Word Ladder",                      "pattern": "Graphs",             "difficulty": "Hard",   "phase": 4, "order": 31, "url": "https://leetcode.com/problems/word-ladder/"},
    # 1D Dynamic Programming
    {"name": "Min Cost Climbing Stairs",         "pattern": "1D Dynamic Programming", "difficulty": "Easy",   "phase": 4, "order": 32, "url": "https://leetcode.com/problems/min-cost-climbing-stairs/"},
    {"name": "House Robber",                     "pattern": "1D Dynamic Programming", "difficulty": "Medium", "phase": 4, "order": 33, "url": "https://leetcode.com/problems/house-robber/"},
    {"name": "House Robber II",                  "pattern": "1D Dynamic Programming", "difficulty": "Medium", "phase": 4, "order": 34, "url": "https://leetcode.com/problems/house-robber-ii/"},
    {"name": "Longest Palindromic Substring",    "pattern": "1D Dynamic Programming", "difficulty": "Medium", "phase": 4, "order": 35, "url": "https://leetcode.com/problems/longest-palindromic-substring/"},
    {"name": "Palindromic Substrings",           "pattern": "1D Dynamic Programming", "difficulty": "Medium", "phase": 4, "order": 36, "url": "https://leetcode.com/problems/palindromic-substrings/"},
    {"name": "Decode Ways",                      "pattern": "1D Dynamic Programming", "difficulty": "Medium", "phase": 4, "order": 37, "url": "https://leetcode.com/problems/decode-ways/"},
    {"name": "Coin Change",                      "pattern": "1D Dynamic Programming", "difficulty": "Medium", "phase": 4, "order": 38, "url": "https://leetcode.com/problems/coin-change/"},
    {"name": "Maximum Product Subarray",         "pattern": "1D Dynamic Programming", "difficulty": "Medium", "phase": 4, "order": 39, "url": "https://leetcode.com/problems/maximum-product-subarray/"},
    {"name": "Word Break",                       "pattern": "1D Dynamic Programming", "difficulty": "Medium", "phase": 4, "order": 40, "url": "https://leetcode.com/problems/word-break/"},
    {"name": "Longest Increasing Subsequence",   "pattern": "1D Dynamic Programming", "difficulty": "Medium", "phase": 4, "order": 41, "url": "https://leetcode.com/problems/longest-increasing-subsequence/"},
    {"name": "Partition Equal Subset Sum",       "pattern": "1D Dynamic Programming", "difficulty": "Medium", "phase": 4, "order": 42, "url": "https://leetcode.com/problems/partition-equal-subset-sum/"},

    # ── Phase 5: Weeks 5-6 — 2D DP, Intervals, Greedy, Bit Manipulation ──────
    # 2D Dynamic Programming
    {"name": "Unique Paths",                     "pattern": "2D Dynamic Programming", "difficulty": "Medium", "phase": 5, "order": 1,  "url": "https://leetcode.com/problems/unique-paths/"},
    {"name": "Longest Common Subsequence",       "pattern": "2D Dynamic Programming", "difficulty": "Medium", "phase": 5, "order": 2,  "url": "https://leetcode.com/problems/longest-common-subsequence/"},
    {"name": "Best Time to Buy and Sell Stock with Cooldown", "pattern": "2D Dynamic Programming", "difficulty": "Medium", "phase": 5, "order": 3, "url": "https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/"},
    {"name": "Coin Change II",                   "pattern": "2D Dynamic Programming", "difficulty": "Medium", "phase": 5, "order": 4,  "url": "https://leetcode.com/problems/coin-change-ii/"},
    {"name": "Target Sum",                       "pattern": "2D Dynamic Programming", "difficulty": "Medium", "phase": 5, "order": 5,  "url": "https://leetcode.com/problems/target-sum/"},
    {"name": "Interleaving String",              "pattern": "2D Dynamic Programming", "difficulty": "Medium", "phase": 5, "order": 6,  "url": "https://leetcode.com/problems/interleaving-string/"},
    {"name": "Edit Distance",                    "pattern": "2D Dynamic Programming", "difficulty": "Medium", "phase": 5, "order": 7,  "url": "https://leetcode.com/problems/edit-distance/"},
    {"name": "Distinct Subsequences",            "pattern": "2D Dynamic Programming", "difficulty": "Hard",   "phase": 5, "order": 8,  "url": "https://leetcode.com/problems/distinct-subsequences/"},
    {"name": "Burst Balloons",                   "pattern": "2D Dynamic Programming", "difficulty": "Hard",   "phase": 5, "order": 9,  "url": "https://leetcode.com/problems/burst-balloons/"},
    # Intervals
    {"name": "Insert Interval",                  "pattern": "Intervals",          "difficulty": "Medium", "phase": 5, "order": 10, "url": "https://leetcode.com/problems/insert-interval/"},
    {"name": "Merge Intervals",                  "pattern": "Intervals",          "difficulty": "Medium", "phase": 5, "order": 11, "url": "https://leetcode.com/problems/merge-intervals/"},
    {"name": "Non-overlapping Intervals",        "pattern": "Intervals",          "difficulty": "Medium", "phase": 5, "order": 12, "url": "https://leetcode.com/problems/non-overlapping-intervals/"},
    {"name": "Meeting Rooms",                    "pattern": "Intervals",          "difficulty": "Easy",   "phase": 5, "order": 13, "url": "https://leetcode.com/problems/meeting-rooms/"},
    {"name": "Meeting Rooms II",                 "pattern": "Intervals",          "difficulty": "Medium", "phase": 5, "order": 14, "url": "https://leetcode.com/problems/meeting-rooms-ii/"},
    {"name": "Minimum Interval to Include Each Query", "pattern": "Intervals",    "difficulty": "Hard",   "phase": 5, "order": 15, "url": "https://leetcode.com/problems/minimum-interval-to-include-each-query/"},
    # Greedy
    {"name": "Maximum Subarray",                 "pattern": "Greedy",             "difficulty": "Medium", "phase": 5, "order": 16, "url": "https://leetcode.com/problems/maximum-subarray/"},
    {"name": "Jump Game",                        "pattern": "Greedy",             "difficulty": "Medium", "phase": 5, "order": 17, "url": "https://leetcode.com/problems/jump-game/"},
    {"name": "Jump Game II",                     "pattern": "Greedy",             "difficulty": "Medium", "phase": 5, "order": 18, "url": "https://leetcode.com/problems/jump-game-ii/"},
    {"name": "Gas Station",                      "pattern": "Greedy",             "difficulty": "Medium", "phase": 5, "order": 19, "url": "https://leetcode.com/problems/gas-station/"},
    {"name": "Hand of Straights",                "pattern": "Greedy",             "difficulty": "Medium", "phase": 5, "order": 20, "url": "https://leetcode.com/problems/hand-of-straights/"},
    {"name": "Merge Triplets to Form Target Triplet", "pattern": "Greedy",        "difficulty": "Medium", "phase": 5, "order": 21, "url": "https://leetcode.com/problems/merge-triplets-to-form-target-triplet/"},
    {"name": "Partition Labels",                 "pattern": "Greedy",             "difficulty": "Medium", "phase": 5, "order": 22, "url": "https://leetcode.com/problems/partition-labels/"},
    {"name": "Valid Parenthesis String",         "pattern": "Greedy",             "difficulty": "Medium", "phase": 5, "order": 23, "url": "https://leetcode.com/problems/valid-parenthesis-string/"},
    # Bit Manipulation
    {"name": "Single Number",                    "pattern": "Bit Manipulation",   "difficulty": "Easy",   "phase": 5, "order": 24, "url": "https://leetcode.com/problems/single-number/"},
    {"name": "Number of 1 Bits",                 "pattern": "Bit Manipulation",   "difficulty": "Easy",   "phase": 5, "order": 25, "url": "https://leetcode.com/problems/number-of-1-bits/"},
    {"name": "Counting Bits",                    "pattern": "Bit Manipulation",   "difficulty": "Easy",   "phase": 5, "order": 26, "url": "https://leetcode.com/problems/counting-bits/"},
    {"name": "Reverse Bits",                     "pattern": "Bit Manipulation",   "difficulty": "Easy",   "phase": 5, "order": 27, "url": "https://leetcode.com/problems/reverse-bits/"},
    {"name": "Missing Number",                   "pattern": "Bit Manipulation",   "difficulty": "Easy",   "phase": 5, "order": 28, "url": "https://leetcode.com/problems/missing-number/"},
    {"name": "Sum of Two Integers",              "pattern": "Bit Manipulation",   "difficulty": "Medium", "phase": 5, "order": 29, "url": "https://leetcode.com/problems/sum-of-two-integers/"},
    {"name": "Reverse Integer",                  "pattern": "Bit Manipulation",   "difficulty": "Medium", "phase": 5, "order": 30, "url": "https://leetcode.com/problems/reverse-integer/"},

    # ── Phase 6: Weeks 7-8 — Mock Interview Pool ─────────────────────────────
    {"name": "Longest Increasing Path in a Matrix", "pattern": "2D Dynamic Programming", "difficulty": "Hard", "phase": 6, "order": 1, "url": "https://leetcode.com/problems/longest-increasing-path-in-a-matrix/"},
    {"name": "Regular Expression Matching",      "pattern": "2D Dynamic Programming", "difficulty": "Hard",   "phase": 6, "order": 2,  "url": "https://leetcode.com/problems/regular-expression-matching/"},
    {"name": "Merge K Sorted Lists",             "pattern": "Linked List",        "difficulty": "Hard",   "phase": 6, "order": 3,  "url": "https://leetcode.com/problems/merge-k-sorted-lists/"},
    {"name": "Reverse Nodes in K-Group",         "pattern": "Linked List",        "difficulty": "Hard",   "phase": 6, "order": 4,  "url": "https://leetcode.com/problems/reverse-nodes-in-k-group/"},
    {"name": "Find the Duplicate Number",        "pattern": "Linked List",        "difficulty": "Medium", "phase": 6, "order": 5,  "url": "https://leetcode.com/problems/find-the-duplicate-number/"},
    {"name": "Walls and Gates",                  "pattern": "Graphs",             "difficulty": "Medium", "phase": 6, "order": 6,  "url": "https://leetcode.com/problems/walls-and-gates/"},
    {"name": "Swim in Rising Water",             "pattern": "Graphs",             "difficulty": "Hard",   "phase": 6, "order": 7,  "url": "https://leetcode.com/problems/swim-in-rising-water/"},
    {"name": "Alien Dictionary",                 "pattern": "Graphs",             "difficulty": "Hard",   "phase": 6, "order": 8,  "url": "https://leetcode.com/problems/alien-dictionary/"},
    {"name": "Longest Common Subsequence (Revisit)", "pattern": "2D Dynamic Programming", "difficulty": "Medium", "phase": 6, "order": 9, "url": "https://leetcode.com/problems/longest-common-subsequence/"},
    {"name": "Course Schedule III",             "pattern": "Graphs",             "difficulty": "Hard",   "phase": 6, "order": 10, "url": "https://leetcode.com/problems/course-schedule-iii/"},
]

PHASE_NAMES = {
    0: "Days 1–3: Python Warmup",
    1: "Week 1: Arrays, Two Pointers, Sliding Window",
    2: "Week 2: Stack, Binary Search, Linked Lists",
    3: "Week 3: Trees",
    4: "Week 4: Heaps, Backtracking, Tries, Graphs, 1D DP",
    5: "Weeks 5–6: 2D DP, Intervals, Greedy, Bit Manipulation",
    6: "Weeks 7–8: Mock Interviews",
}

PHASE_DAY_RANGES = {
    0: (0, 2),    # days 0-2 from start (3 days)
    1: (3, 9),    # days 3-9 (7 days)
    2: (10, 16),  # days 10-16
    3: (17, 23),  # days 17-23
    4: (24, 30),  # days 24-30
    5: (31, 44),  # days 31-44 (14 days)
    6: (45, 999), # days 45+ (open-ended)
}
