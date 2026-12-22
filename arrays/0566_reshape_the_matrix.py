"""
LeetCode 566: Reshape the Matrix
Problem: Reshape a matrix into r rows and c columns without changing its elements.
Approach: Check if the total number of elements matches r * c. Create a new matrix of size r * c.
Traverse the original matrix and map elements using count // c and count % c.
Time: O(m * n)
Space: O(r * c)
"""
class Solution:
    def matrixReshape(self, mat: List[List[int]], r: int, c: int) -> List[List[int]]:
        m, n = len(mat), len(mat[0])
        if m * n != r * c:
            return mat
        result = [[0] * c for _ in range(r)]
        count = 0
        for i in range(m):
            for j in range(n):
                result[count // c][count % c] = mat[i][j]
                count += 1
        return result
