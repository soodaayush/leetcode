# https://leetcode.com/problems/search-a-2d-matrix/

# You are given an m x n integer matrix with the following two properties:
# Each row is sorted in non-decreasing order.
# The first integer of each row is greater than the last integer of the previous row.
# Given an integer target, return true if target is in matrix or false otherwise.
# You must write a solution in O(log(m * n)) time complexity.

# Time Complexity: O(log(m * n))
# Space Complexity: O(1)

class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        low = 0
        high = len(matrix) - 1
        selected_row = 0

        while low <= high:
            mid = low + (high - low) // 2

            if matrix[mid][0] <= target <= matrix[mid][-1]:
                selected_row = mid
                break
            elif matrix[mid][0] > target:
                high = mid - 1
            elif matrix[mid][0] < target and matrix[mid][-1] < target:
                low = mid + 1

        low = 0
        high = len(matrix[selected_row]) - 1

        while low <= high:
            mid = low + (high - low) // 2

            if matrix[selected_row][mid] == target:
                return True
            elif matrix[selected_row][mid] < target:
                low = mid + 1
            elif matrix[selected_row][mid] > target:
                high = mid - 1

        return False


soln = Solution()

matrix = [[1]]
target = 1

print(soln.searchMatrix(matrix, target))
