"""
LeetCode 1791: Find Center of Star Graph
Problem: Find the center node of a star graph.
Approach: Compare the first two edges. The common node between them is the center.
Time: O(1)
Space: O(1)
"""
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        return (set(edges[0]) & set(edges[1])).pop()
