"""
LeetCode 219: Contains Duplicate II
Problem: Given an integer array nums and an integer k, return true if there are 
two distinct indices `i` and `j` in the array such that `nums[i] == nums[j]` and `abs(i - j) <= k`.  
Approach: Store the last seen index of each number in a hash map.
If the same number appears again within k indices, return True.
Time: O(n)
Space: O(n)
"""
class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        temp = set()
        for i,num in enumerate(nums):
            if num in temp:
                return True
            temp.add(num)
            if len(temp) > k:
                temp.remove(nums[i-k])
        return False
