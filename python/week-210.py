# https://leetcode.com/problems/count-number-of-nice-subarrays/

# Given an array of integers nums and an integer k. A continuous subarray is
# called nice if there are k odd numbers on it.

# Return the number of nice sub-arrays.

# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        def count_at_most(m):
            left = 0
            odd_nums = 0
            subarrays = 0

            for right in range(len(nums)):
                if nums[right] % 2 != 0:
                    odd_nums += 1

                while odd_nums > m:
                    if nums[left] % 2 != 0:
                        odd_nums -= 1

                    left += 1

                subarrays += (right - left) + 1

            return subarrays

        return count_at_most(k) - count_at_most(k - 1)


soln = Solution()

nums = [2,2,2,1,2,2,1,2,2,2]
k = 2

print(soln.numberOfSubarrays(nums, k))