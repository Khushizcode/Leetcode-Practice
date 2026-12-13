"""
LeetCode 463: Island Perimeter
Problem: Given a grid where 1 represents land and 0 represents water, return the perimeter of the island.
The grid contains exactly one island, and the island does not have any lakes.
Approach: Use Grid Traversal + Counting.
1. Traverse every cell in the grid.
2. If the cell contains 0, skip it.
3. If the cell contains 1, initially add 4 to the perimeter.
4. For every shared side with another land cell,
   subtract 2 from the perimeter.
5. Return the total perimeter.
Time: O(m * n)
Space: O(1)
"""
class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        perimeter = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    perimeter += 4
                    if i > 0 and grid[i - 1][j] == 1:
                        perimeter -= 2
                    if j > 0 and grid[i][j - 1] == 1:
                        perimeter -= 2
        return perimeter
