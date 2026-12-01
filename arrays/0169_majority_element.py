"""
LeetCode 169: Majority Element
Problem: Given an array nums of size n, return the majority element.
The majority element is the element that appears more than ⌊n / 2⌋ times. 
You may assume that the majority element always exists in the array.
Approach: If the majority element is more than ⌊n / 2⌋ times then it will occupy the middle position in a sorted array.
Time: O(n)
Space: O(1)
"""
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        nums.sort()
        n = len(nums)//2
        major = nums[n]
        return major
