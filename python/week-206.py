# https://leetcode.com/problems/maximum-erasure-value/

# You are given an array of positive integers nums and want to erase a subarray
# containing unique elements. The score you get by erasing the subarray is equal
# to the sum of its elements.

# Return the maximum score you can get by erasing exactly one subarray.

# An array b is called to be a subarray of a if it forms a contiguous
# subsequence of a, that is, if it is equal to a[l],a[l+1],...,a[r] for
# some (l,r).

# Time Complexity: O(n)
# Space Complexity: O(n)

class Solution:
    def maximumUniqueSubarray(self, nums: list[int]) -> int:
        unique_nums = set()

        left = 0
        max_score = 0
        total = 0

        for right in range(len(nums)):
            while nums[right] in unique_nums:
                unique_nums.remove(nums[left])
                total -= nums[left]
                left += 1

            unique_nums.add(nums[right])
            total += nums[right]
            max_score = max(total, max_score)

        return max_score

soln = Solution()

nums = [50,40,50,1,2,1,4,5]

print(soln.maximumUniqueSubarray(nums))