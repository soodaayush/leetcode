# https://leetcode.com/problems/valid-perfect-square/

# Given a positive integer num, return true if num is a perfect square or
# false otherwise.

# A perfect square is an integer that is the square of an integer. In other
# words, it is the product of some integer with itself.

# You must not use any built-in library function, such as sqrt.

# Time Complexity: O(log n)
# Space Complexity: O(1)

class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        low = 1
        high = num

        while low <= high:
            mid = low + (high - low) // 2

            if mid * mid == num:
                return True
            elif mid * mid < num:
                low = mid + 1
            elif mid * mid > num:
                high = mid - 1

        return False

soln = Solution()

num = 16

print(soln.isPerfectSquare(num))