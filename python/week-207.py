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