"""
LeetCode 228: Summary Ranges
Problem: Given a sorted array of unique integers, return the smallest
sorted list of ranges that cover all the numbers in the array.
Approach: Use two pointers to identify consecutive numbers. Store the starting number of each range and move forward
while the next number is exactly one greater than the current number. If start == end, add a single number.
Otherwise, add the range in "start->end" format.
Time: O(n)
Space: O(n) for the result
"""
class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        result = []
        i = 0
        while i < len(nums):
            start = nums[i]
            while i+1 < len(nums) and nums[i+1] == nums[i] + 1:
                i += 1
            end = nums[i]
            if start == end:
                result.append(str(start))
            else:
                result.append(f"{start}->{end}")
            i += 1
        return result
