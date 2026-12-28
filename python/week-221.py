# https://leetcode.com/problems/search-a-2d-matrix-ii/

# Write an efficient algorithm that searches for a value target in an m x n
# integer matrix matrix. This matrix has the following properties:

# Integers in each row are sorted in ascending from left to right.
# Integers in each column are sorted in ascending from top to bottom.

# Time Complexity: O(m + n)
# Space Complexity: O(1)

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row = 0
        total_rows = len(matrix)
        total_cols = len(matrix[0]) * total_rows
        col = len(matrix[0]) - 1

        while row < total_rows and col < total_cols and row >= 0 and col >= 0:
            if matrix[row][col] == target:
                return True
            elif matrix[row][col] > target:
                col -= 1
            elif matrix[row][col] < target:
                row += 1

        return False

soln = Solution()

matrix = [[-5]]
target = -10

print(soln.searchMatrix(matrix, target))