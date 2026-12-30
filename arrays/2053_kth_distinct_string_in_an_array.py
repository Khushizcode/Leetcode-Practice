"""
LeetCode 2053: Kth Distinct String in an Array
Problem: Find the kth distinct string in an array, preserving the original order.
Approach: Count the frequency of each string using a hash map. Traverse the array again and consider strings with frequency 1.
Decrease k for each distinct string and return when k becomes zero.
Time: O(n)
Space: O(n)
"""
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = {}
        for s in arr:
            freq[s] = freq.get(s,0) + 1 
        for s in arr:
            if freq[s] == 1:
                k -= 1
                if k == 0:
                    return s
        return ""
        
