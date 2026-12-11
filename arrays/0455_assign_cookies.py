"""
LeetCode 455: Assign Cookies
Problem: Each child has a greed factor g[i], and each cookie has a size s[j].
A child can be satisfied if the cookie size is greater than or equal to their greed factor.
Each child can receive at most one cookie. Return the maximum number of content children.
Approach: Use Greedy Algorithm + Two Pointers.
1. Sort both arrays in ascending order.
2. Use i to traverse children and j to traverse cookies.
3. If the current cookie size is greater than or equal
   to the child's greed factor, assign the cookie.
4. Increment i to move to the next child.
5. Increment j to check the next cookie.
6. Return i as the total number of satisfied children.
Time: O(n log n + m log m)
Space: O(1) auxiliary space (excluding sorting implementation).
"""
class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort()
        s.sort()
        i, j = 0, 0
        while i < len(g) and j < len(s):
            if s[j] >= g[i]:
                i += 1
            j += 1
        return i
