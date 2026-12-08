"""
LeetCode 349: Intersection of Two Arrays
Problem: Given two integer arrays nums1 and nums2, return an array containing their intersection.
Each element in the result must be unique.
Approach: Use Sets to find common elements.
1. Convert both arrays into sets to remove duplicates.
2. Use the & (intersection) operator to find common elements.
3. Convert the resulting set into a list.
Time: O(n + m)
Space: O(n + m)
"""
class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        set1 = set(nums1)
        set2 = set(nums2)
        return list(set1 & set2)
