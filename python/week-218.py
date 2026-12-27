# https://leetcode.com/problems/find-the-smallest-divisor-given-a-threshold/

# Given an array of integers nums and an integer threshold, we will choose a
# positive integer divisor, divide all the array by it, and sum the
# division's result. Find the smallest divisor such that the result mentioned
# above is less than or equal to threshold.

# Each result of the division is rounded to the nearest integer greater than
# or equal to that element. (For example: 7/3 = 3 and 10/2 = 5).

# The test cases are generated so that there will be an answer.

# Time Complexity: O(n log(max(piles)))
# Space Complexity: O(1)

import math

class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        low = 1
        high = max(nums)
        best_divisor = 0

        while low <= high:
            mid = low + (high - low) // 2
            current_sum = 0

            for i in nums:
                current_sum += math.ceil(i / mid)

            if current_sum <= threshold:
                best_divisor = mid
                high = mid - 1
            else:
                low = mid + 1

        return best_divisor


soln = Solution()

nums = [1, 2, 5, 9]
threshold = 6

print(soln.smallestDivisor(nums, threshold))