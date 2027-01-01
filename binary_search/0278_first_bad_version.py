"""
LeetCode 278: First Bad Version
Problem: Find the first bad version using the isBadVersion API.
Approach: Apply binary search on versions from 1 to n. If mid is bad, search in the left half.
Otherwise, search in the right half. Return left when both pointers meet.
Time: O(log n)
Space: O(1)
"""
class Solution:
    def firstBadVersion(self, n: int) -> int:
        left = 1
        right = n
        while left < right:
            mid = left + (right - left) // 2
            if isBadVersion(mid):
                right = mid
            else:
                left = mid + 1
        return left
