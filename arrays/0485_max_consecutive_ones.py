"""
LeetCode 485: Max Consecutive Ones
Problem: Given a binary array nums, return the maximum number of consecutive 1s in the array.
Approach: Use a Single Traversal with a Counter.
1. Initialize count and res to 0.
2. Traverse each element in the array.
3. If the element is 0, reset count to 0.
4. If the element is 1, increment count.
5. Update res with the maximum value of count.
6. Return res.
Time: O(n)
Space: O(1)
"""
class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        res = 0
        count = 0

        for n in nums:
            if n == 0:
                count = 0
            else:
                count += 1
            
            if res < count:
                res = count
        
        return res
