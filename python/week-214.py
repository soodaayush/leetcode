# https://leetcode.com/problems/minimum-operations-to-write-the-letter-y-on-a-grid/

# You are given a 0-indexed n x n grid where n is odd, and grid[r][c] is 0,
# 1, or 2.

# We say that a cell belongs to the Letter Y if it belongs to one of the
# following:
# - The diagonal starting at the top-left cell and ending at the center cell
# of the grid.
# - The diagonal starting at the top-right cell and ending at the center cell
# of the grid.
# - The vertical line starting at the center cell and ending at the bottom
# border of the grid.

# The Letter Y is written on the grid if and only if:
# - All values at cells belonging to the Y are equal.
# - All values at cells not belonging to the Y are equal.
# - The values at cells belonging to the Y are different from the values at
# cells not belonging to the Y.

# Return the minimum number of operations needed to write the letter Y on the
# grid given that in one operation you can change the value at any cell to 0,
# 1, or 2.

# Time Complexity: O(n^2)
# Space Complexity: O(1)

from collections import defaultdict

class Solution:
    def minimumOperationsToWriteY(self, grid: List[List[int]]) -> int:
        n = len(grid)
        mid = n // 2

        best = n * n

        y_cell = defaultdict(int)
        non_y_cell = defaultdict(int)

        for i in range(n):
            for j in range(len(grid[i])):
                if ((i == j and i <= mid) or (i + j == n - 1 and i <= mid) or
                        (j == mid and i >= mid)):
                    y_cell[grid[i][j]] += 1
                else:
                    non_y_cell[grid[i][j]] += 1

        for i in range(3):
            for j in range(3):
                if i != j:
                    keep = y_cell[i] + non_y_cell[j]
                    cost = n * n - keep
                    best = min(best, cost)

        return best



soln = Solution()

grid = [[1, 2, 2], [1, 1, 0], [0, 1, 0]]

print(soln.minimumOperationsToWriteY(grid))