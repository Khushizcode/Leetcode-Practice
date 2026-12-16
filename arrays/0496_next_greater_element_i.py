"""
LeetCode 496: Next Greater Element I
Problem: Find the next greater element for each element of nums1 in nums2.
Approach: Traverse nums2 in reverse using a monotonic decreasing stack. Store each element's next greater element in a dictionary.
Build the result using dictionary lookups.
Time: O(n + m)
Space: O(n)
"""
class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        result = {}
        stack = []
        for num in reversed(nums2):
            while stack and stack[-1] <= num:
                stack.pop()
            result[num] = -1 if not stack else stack[-1]
            stack.append(num)
        return [result[num] for num in nums1]
