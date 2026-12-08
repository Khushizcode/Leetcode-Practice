"""
LeetCode 303: Range Sum Query - Immutable
Problem: Given an integer array nums, handle multiple queries of the form sumRange(left, right), which returns the sum of elements
between indices left and right (both inclusive).
Approach: Use Prefix Sum. Create a prefix sum array where each element stores the sum of all previous elements, 
including the current element. 
For each query, calculate the range sum using:
prefix[right + 1] - prefix[left].
Time: Initialization: O(n)
sumRange: O(1)
Space: O(n)
"""
class NumArray:
    def __init__(self, nums: list[int]):
        self.prefix = [0]
        for num in nums:
            self.prefix.append(self.prefix[-1] + num)

    def sumRange(self, left: int, right: int) -> int:
        return self.prefix[right + 1] - self.prefix[left]
