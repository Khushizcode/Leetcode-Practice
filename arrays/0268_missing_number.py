"""
LeetCode 268: Missing Number
Problem: Given an array nums containing n distinct numbers in the range [0, n], return the only number in the range that is missing from the array.
Approach: Use the XOR (^) operator to find the missing number.
XOR properties:
1. a ^ a = 0
2. a ^ 0 = a
3. XOR is commutative and associative.
First, XOR all numbers from 0 to n.Then, XOR all elements of the given array.
All numbers that appear in both will cancel out, leaving only the missing number.
Time: O(n)
Space: O(1)
"""
class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        for i in range(1,n+1):
            ans = ans ^ i
        for i in range(n):
            ans = ans^nums[i]
        return ans
