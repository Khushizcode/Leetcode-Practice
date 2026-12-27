"""
LeetCode 605: Can Place Flowers
Problem: Determine if n new flowers can be planted without violating the no-adjacent-flowers rule.
Approach: Traverse the flowerbed and check current, left, and right plots. Plant a flower if all available plots are empty.
Decrease n after planting and return True when n becomes zero.
Time: O(n)
Space: O(1)
"""
class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        for i in range(len(flowerbed)):
            if n == 0:
                return True
            if (flowerbed[i] == 0 and
                (i == 0 or flowerbed[i-1] == 0) and
                (i == len(flowerbed)-1 or flowerbed[i+1] == 0)):
                flowerbed[i] = 1
                n -= 1
            if n == 0:
                return True
        return False
