# https://leetcode.com/problems/max-consecutive-ones-iii/

# Given a binary array nums and an integer k, return the maximum number of
# consecutive 1's in the array if you can flip at most k 0's.

# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        nums_len = len(nums)
        zeroes = 0
        left = 0
        score = 0

        for right in range(nums_len):
            if nums[right] == 0:
                if zeroes >= k:
                    while nums[left] != 0:
                        left += 1

                    left += 1
                else:
                    zeroes += 1

            score = max(score, (right - left) + 1)

        return score


soln = Solution()

nums = [1,1,1,0,0,0,1,1,1,1,0]
k = 2

print(soln.longestOnes(nums, k))