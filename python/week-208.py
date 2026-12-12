# https://leetcode.com/problems/frequency-of-the-most-frequent-element/

# The frequency of an element is the number of times it occurs in an array.

# You are given an integer array nums and an integer k. In one operation, you
# can choose an index of nums and increment the element at that index by 1.

# Return the maximum possible frequency of an element after performing at most
# k operations.

# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def maxFrequency(self, nums: list[int], k: int) -> int:
        nums.sort()

        left = 0
        window_sum = 0
        best_size = 0

        for right in range(len(nums)):
            window_sum += nums[right]
            cost = (right - left + 1) * nums[right] - window_sum

            while cost > k:
                window_sum -= nums[left]
                left += 1
                cost = (right - left + 1) * nums[right] - window_sum

            best_size = max(best_size, (right - left) + 1)

        return best_size

soln = Solution()

nums = [1, 4, 8, 13]
k = 5

print(soln.maxFrequency(nums, k))