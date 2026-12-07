"""
LeetCode 283: Move Zeroes
Problem: Given an integer array nums, move all 0s to the end while maintaining the relative order of non-zero elements.
Approach: Use the Two Pointer technique. The left pointer tracks the position where the next non-zero element should be placed.
The right pointer traverses the array to find non-zero elements. When a non-zero element is found, swap it with the
element at the left pointer and increment left. This moves all zeroes to the end while maintaining the relative order of non-zero elements.
Time: O(n)
Space: O(1)
"""
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        left = 0

        for right in range(len(nums)):
            if nums[right] != 0:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
