# https://leetcode.com/problems/number-of-subarrays-that-match-a-pattern-i/

# You are given a 0-indexed integer array nums of size n, and a 0-indexed
# integer array pattern of size m consisting of integers -1, 0, and 1.

# A subarray nums[i..j] of size m + 1 is said to match the pattern if the
# following conditions hold for each element pattern[k]:
# - nums[i + k + 1] > nums[i + k] if pattern[k] == 1.
# - nums[i + k + 1] == nums[i + k] if pattern[k] == 0.
# - nums[i + k + 1] < nums[i + k] if pattern[k] == -1.

# Return the count of subarrays in nums that match the pattern.

# Time Complexity: O(m + n)
# Space Complexity: O(1)

class Solution:
    def countMatchingSubarrays(self, nums: List[int],
                               pattern: List[int]) -> int:
        count = 0
        pattern_len = len(pattern) + 1

        for i, el in enumerate(nums):
            valid = True

            if i <= len(nums) - pattern_len:
                for k, el in enumerate(pattern):
                    if pattern[k] == -1 and nums[i + k + 1] >= nums[i + k]:
                        valid = False
                    elif pattern[k] == 0 and nums[i + k + 1] != nums[i + k]:
                        valid = False
                    elif pattern[k] == 1 and nums[i + k + 1] <= nums[i + k]:
                        valid = False

                if valid:
                    count += 1

        return count



soln = Solution()

nums = [1,4,4,1,3,5,5,3]
pattern = [1, 0, -1]

print(soln.countMatchingSubarrays(nums, pattern))