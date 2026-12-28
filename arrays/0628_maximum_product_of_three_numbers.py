"""
LeetCode 628: Maximum Product of Three Numbers
Problem: Find the maximum product of any three numbers in an array.
Approach: Sort the array in ascending order. Compare the product of the three largest numbers 
with the product of the two smallest numbers and the largest number.
Time: O(n log n)
Space: O(1) auxiliary space
"""
class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        nums.sort()
        return max(
            nums[-1] * nums[-2] * nums[-3],
            nums[0] * nums[1] * nums[-1]
        )
