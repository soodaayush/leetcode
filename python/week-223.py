# https://leetcode.com/problems/split-array-largest-sum/

# Given an integer array nums and an integer k, split nums into k non-empty
# subarrays such that the largest sum of any subarray is minimized.

# Return the minimized largest sum of the split.

# A subarray is a contiguous part of the array.

# Time Complexity: O(n log(S - M)), low = M, high = S
# Space Complexity: O(1)

class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        low = max(nums)
        high = sum(nums)
        best_sum = 0

        while low <= high:
            mid = low + (high - low) // 2
            pieces = 1
            current = mid

            for i in nums:
                if current - i < 0:
                    pieces += 1
                    current = mid

                current -= i

            if pieces <= k:
                high = mid - 1
                best_sum = mid
            elif pieces > k:
                low = mid + 1

        return best_sum


soln = Solution()

nums = [7, 2, 5, 10, 8]
k = 2

print(soln.splitArray(nums, k))