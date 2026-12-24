"""
LeetCode 594: Longest Harmonious Subsequence
Problem: Find the longest subsequence where the maximum and minimum values differ by exactly 1.
Approach: Count the frequency of each number using a hash map. Check consecutive numbers and find the maximum combined frequency.
Time: O(n)
Space: O(n)
"""
class Solution:
    def findLHS(self, nums: list[int]) -> int:
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        length = 0
        for num in freq:
            if num + 1 in freq:
                length = max(length, freq[num] + freq[num + 1])
        return length
