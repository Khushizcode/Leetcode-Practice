"""
LeetCode 136: Single Number
Problem: Given a non-empty array of integers nums, every element appears twice except for one. Find that single one.
You must implement a solution with a linear runtime complexity and use only constant extra space.
Approach: Using XOR operator as it is commutative and A XOR A = 0.
Time: O(n)
Space: O(1)
"""
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        temp = 0
        for n in nums:
            temp ^= n
        return temp
