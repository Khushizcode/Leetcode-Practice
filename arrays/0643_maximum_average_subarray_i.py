"""
LeetCode 643: Maximum Average Subarray I
Problem: Find the maximum average of any contiguous subarray of length k.
Approach: Calculate the sum of the first k elements. Slide the window by subtracting the outgoing element and adding the incoming element.
Track the maximum window sum and divide it by k.
Time: O(n)
Space: O(1)
"""
class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        window_sum = sum(nums[:k])
        max_sum = window_sum
        for i in range(k, len(nums)):
            window_sum = window_sum - nums[i-k] + nums[i]
            max_sum = max(max_sum, window_sum)
        return max_sum / k
    
