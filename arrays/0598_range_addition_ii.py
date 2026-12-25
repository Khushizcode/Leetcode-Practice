"""
LeetCode 598: Range Addition II
Problem: Find the number of maximum elements in an m x n matrix after performing increment operations.
Approach: Find the minimum row and column values across all operations. The common intersection of all operations contains maximum elements.
Return the product of minimum rows and minimum columns.
Time: O(k)
Space: O(1)
"""
class Solution:
    def maxCount(self, m: int, n: int, ops: list[list[int]]) -> int:
        min_row = m
        min_col = n
        for a, b in ops:
            min_row = min(min_row, a)
            min_col = min(min_col, b)
        return min_row * min_col
