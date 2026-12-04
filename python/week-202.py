# https://leetcode.com/problems/subarray-product-less-than-k/

# You are given an array of integers nums and an integer k.

# Return the number of contiguous subarrays where the product of all the
# elements in the subarray is strictly less than k.

# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        if k <= 1:
            return 0

        left = 0
        count = 0
        product = 1

        for right in range(len(nums)):
            product *= nums[right]

            while product >= k:
                product //= nums[left]
                left += 1

            count += (right - left) + 1

        return count

soln = Solution()

nums = [1,2,3]
k = 0

print(soln.numSubarrayProductLessThanK(nums, k))