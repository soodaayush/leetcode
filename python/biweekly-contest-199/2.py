# https://leetcode.com/problems/longest-valid-subarray-with-missing-average/

# You are given an integer array nums.

# A subarray is considered valid if it satisfies both of the following
# conditions:
# The sum of its elements is divisible by its length.
# Its average does not appear among the elements of the subarray.

# The average of a subarray is the sum of all its elements divided by its
# length.

# Return the length of the longest valid subarray. If no valid subarray
# exists, return 0.

# A subarray is a contiguous non-empty sequence of elements within an array.

# Time Complexity: O(n^2)
# Space Complexity: O(n)

class Solution:
    def longestValidSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        longest = 0

        for left in range(n):
            if n - left <= longest:
                break

            curr_sum = 0
            seen = set()

            for right in range(left, n):
                num = nums[right]
                curr_sum += num
                seen.add(num)

                length = right - left + 1

                if curr_sum % length == 0 and (curr_sum // length) not in seen:
                    if length > longest:
                        longest = length

        return longest

soln = Solution()

nums = [2,1,3,2]

print(soln.longestValidSubarray(nums))