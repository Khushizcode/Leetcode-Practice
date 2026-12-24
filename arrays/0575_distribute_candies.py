"""
LeetCode 575: Distribute Candies
Problem: Maximize the number of different candy types given to the sister.
Approach: Store all unique candy types in a set. Return the minimum of unique candy types and half the total candies.
Time: O(n)
Space: O(n)
"""
class Solution:
    def distributeCandies(self, candyType: list[int]) -> int:
        limit = len(candyType) // 2
        unique = set()
        for candy in candyType:
            unique.add(candy)
            if len(unique) == limit:
                return limit
        return len(unique)
