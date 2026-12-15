# https://leetcode.com/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/

# Given an array of integers arr and two integers k and threshold, return the
# number of sub-arrays of size k and average greater than or equal to threshold.

# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        current_sum = 0
        left = 0
        count = 0
        min_sum = threshold * k

        for right in range(len(arr)):
            current_sum += arr[right]

            if (right - left) + 1 == k:
                if current_sum >= min_sum:
                    count += 1

                current_sum -= arr[left]
                left += 1

        return count


soln = Solution()

arr = [2, 2, 2, 2, 5, 5, 5, 8]
k = 3
threshold = 4

print(soln.numOfSubarrays(arr, k, threshold))