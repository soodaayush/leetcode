# https://leetcode.com/problems/count-negative-numbers-in-a-sorted-matrix/

# Given a m x n matrix grid which is sorted in non-increasing order both
# row-wise and column-wise, return the number of negative numbers in grid.

# Time Complexity: O(n log m)
# Space Complexity: O(1)

class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        count = 0

        for row in grid:
            left = 0
            right = len(row) - 1

            while left <= right:
                mid = left + (right - left) // 2

                if row[mid] >= 0:
                    left = mid + 1
                else:
                    count += (right - mid) + 1
                    right = mid - 1

        return count


soln = Solution()

grid = [[3, 2], [1, 0]]

print(soln.countNegatives(grid))