"""
LeetCode 561: Array Partition
Problem: Divide an array into n pairs to maximize the sum of minimum values.
Approach: Sort the array in ascending order. Pair adjacent elements and add the smaller element of each pair.
Time: O(n log n)
Space: O(1) auxiliary space
"""
class Solution:
    def arrayPairSum(self, nums: List[int]) -> int:
        nums.sort()
        total = 0
        for i in range(0,len(nums),2):
            total += nums[i]
        return total
