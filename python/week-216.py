# https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/

# Given an array of integers nums sorted in non-decreasing order, find the
# starting and ending position of a given target value.

# If target is not found in the array, return [-1, -1].

# You must write an algorithm with O(log n) runtime complexity.

# Time Complexity: O(log n)
# Space Complexity: O(1)

class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        if len(nums) == 0: return [-1, -1]

        low = 0
        high = len(nums) - 1
        first_pos = -1
        second_pos = -1

        while low <= high:
            mid = low + (high - low) // 2

            if nums[mid] == target:
                first_pos = mid
                high = mid - 1
            elif nums[mid] < target:
                low = mid + 1
            elif nums[mid] > target:
                high = mid - 1

        low = first_pos
        high = len(nums) - 1

        while low <= high:
            mid = low + (high - low) // 2

            if nums[mid] == target:
                second_pos = mid
                low = mid + 1
            elif nums[mid] < target:
                low = mid + 1
            elif nums[mid] > target:
                high = mid - 1

        return [first_pos, second_pos]


soln = Solution()

nums = [2,2]
target = 2

print(soln.searchRange(nums, target))