"""
LeetCode 217: Contains Duplicate
Problem: Given an integer array nums, return true if any value appears at least twice in the array, 
and return false if every element is distinct.
Approach: Use a hash set to track seen numbers.
Time: O(n)
Space: O(n)
"""
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()
        for i in nums:
            if i in seen:
                return True
            seen.add(i)
        return False
