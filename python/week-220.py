# https://leetcode.com/problems/peak-index-in-a-mountain-array/

# You are given an integer mountain array arr of length n where the values
# increase to a peak element and then decrease.

# Return the index of the peak element.

# Your task is to solve it in O(log(n)) time complexity.

# Time Complexity: O(log n)
# Space Complexity: O(1)

class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        left = 0
        right = len(arr) - 1

        while left < right:
            mid = left + (right - left) // 2

            if arr[mid] < arr[mid + 1]:
                left = mid + 1
            else:
                right = mid

        return left

soln = Solution()

arr = [0, 1, 0]

print(soln.peakIndexInMountainArray(arr))