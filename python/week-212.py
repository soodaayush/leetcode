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