"""
LeetCode 448: Find All Numbers Disappeared in an Array
Problem:
Given an array of n integers in the range [1, n], find all numbers that are missing from the array.
Approach: Use In-place Index Marking.
1. Traverse each element in the array.
2. Find its corresponding index using abs(value) - 1.
3. Mark the element at that index as negative.
4. Negative values indicate that the number is present.
5. Traverse the array again and collect indices
   whose values are still positive.
6. Return those indices + 1 as missing numbers.
Time: O(n)
Space: O(1) auxiliary space
"""
class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        for value in nums:
            index = abs(value) - 1
            if nums[index] > 0:
                nums[index] = -nums[index]

        return [i + 1 for i, value in enumerate(nums) if value > 0]
