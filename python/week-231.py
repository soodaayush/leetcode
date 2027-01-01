# https://leetcode.com/problems/find-k-th-smallest-pair-distance/

# The distance of a pair of integers a and b is defined as the absolute
# difference between a and b.

# Given an integer array nums and an integer k, return the kth smallest
# distance among all the pairs nums[i] and nums[j] where 0 <= i < j <
# nums.length.

# Time Complexity: O(n log n + n log W), n = len(nums), W = max - min
# Space Complexity: O(n)

class Solution:
    def smallestDistancePair(self, nums: list[int], k: int) -> int:
        low = 0
        high = max(nums) - min(nums)
        nums.sort()

        min_gap = high

        while low <= high:
            mid = low + (high - low) // 2
            gap_count = 0

            left = 0

            for right in range(len(nums)):
                while abs(nums[right] - nums[left]) > mid:
                    left += 1

                gap_count += right - left

            if gap_count >= k:
                high = mid - 1
                min_gap = mid
            else:
                low = mid + 1

        return min_gap



soln = Solution()

nums = [62,100,4]
k = 2

print(soln.smallestDistancePair(nums, k))
