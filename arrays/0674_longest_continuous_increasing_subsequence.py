"""
LeetCode 674: Longest Continuous Increasing Subsequence
Problem: Find the length of the longest continuous strictly increasing subsequence.
Approach: Traverse the array and compare consecutive elements. Increase the count if the sequence is increasing.
Reset the count when the sequence breaks. Track the maximum length.
Time: O(n)
Space: O(1)
"""
class Solution:
    def findLengthOfLCIS(self, nums: list[int]) -> int:
        if not nums:
            return 0
        count = 1
        max_count = 1
        for i in range(1, len(nums)):
            if nums[i] > nums[i - 1]:
                count += 1
            else:
                count = 1
            max_count = max(max_count, count)
        return max_count
