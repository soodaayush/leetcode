# https://leetcode.com/problems/maximum-sum-of-distinct-subarrays-with-length-k

# You are given an integer array nums and an integer k. Find the maximum
# subarray sum of all the subarrays of nums that meet the following conditions:

# The length of the subarray is k, and
# All the elements of the subarray are distinct.

# Return the maximum subarray sum of all the subarrays that meet the conditions.
# If no subarray meets the conditions, return 0.

# A subarray is a contiguous non-empty sequence of elements within an array.

# Time Complexity: O(n)
# Space Complexity: O(n)

class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        left = 0
        current_sum = 0
        max_sum = 0
        current_nums = set()

        for right in range(len(nums)):
            while nums[right] in current_nums:
                current_nums.remove(nums[left])
                current_sum -= nums[left]
                left += 1

            current_sum += nums[right]
            current_nums.add(nums[right])

            if len(current_nums) == k:
                max_sum = max(max_sum, current_sum)
                current_nums.remove(nums[left])
                current_sum -= nums[left]
                left += 1

        return max_sum


soln = Solution()

nums = [1, 5, 4, 2, 9, 9, 9]
k = 3

print(soln.maximumSubarraySum(nums, k))