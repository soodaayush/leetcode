# https://leetcode.com/problems/sum-of-integer-scores/

# You are given an array of integers nums.

# To find the score of an integer, add up each digit every time it appears,
# but only for digits that appear at least twice. If no digit appears at
# least twice, the score is 0.

# Return the sum of the scores of all integers in nums.

# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def scoresSum(self, nums: list[int]) -> int:
        sum = 0

        for i in nums:
            for j in str(i):
                if str(i).count(j) >= 2:
                    sum += int(j)

        return sum

soln = Solution()

nums = [121, 345, 777]

print(soln.scoresSum(nums))