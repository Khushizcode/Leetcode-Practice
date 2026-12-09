"""
LeetCode 350: Intersection of Two Arrays II
Problem: Given two integer arrays nums1 and nums2, return their intersection.
Each element must appear as many times as it occurs in both arrays. The result can be returned in any order.
Approach: Use a Hash Map (Dictionary) to count element frequencies.
1. Count the frequency of each element in nums1.
2. Traverse nums2 and check if the element exists in the dictionary
   with a frequency greater than 0.
3. If found, add it to the result and decrease its frequency by 1.
4. Return the result.
Time: O(n + m)
Space: O(n)
"""
class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        freq = {}
        for num in nums1:
            freq[num] = freq.get(num, 0) + 1
        result = []
        for num in nums2:
            if freq.get(num, 0) > 0:
                result.append(num)
                freq[num] -= 1
        return result
