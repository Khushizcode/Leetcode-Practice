"""
LeetCode 414: Third Maximum Number
Problem: Given an integer array nums, return the third distinct maximum number. 
If the third maximum does not exist, return the maximum number.
Approach: Use Set and Sorting.
1. Convert the array into a set to remove duplicate elements.
2. Sort the unique elements in ascending order.
3. Check if the number of distinct elements is less than 3.
4. If less than 3, return the maximum element.
5. Otherwise, return the third maximum using listt[-3].
Time: O(n log n)
Space: O(n)
"""
class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        listt = sorted(set(nums))
        n = len(listt)
        if n < 3:
            return max(listt)
        return listt[-3]
