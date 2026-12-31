"""
LeetCode 645: Set Mismatch
Problem: Find the duplicated and missing numbers in an array.
Approach: Count the frequency of each number using a hash map. Traverse numbers from 1 to n to identify the duplicate and missing numbers.
Time: O(n)
Space: O(n)
"""
class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        freq = {}
        duplicate, missing = 0, 0
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        for num in range(1, len(nums) + 1):
            if freq.get(num, 0) == 2:
                duplicate = num
            elif freq.get(num, 0) == 0:
                missing = num
        return [duplicate, missing]
