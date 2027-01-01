# https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/

# You are given an integer array bloomDay, an integer m and an integer k.

# You want to make m bouquets. To make a bouquet, you need to use k adjacent
# flowers from the garden.

# The garden consists of n flowers, the ith flower will bloom in the
# bloomDay[i] and then can be used in exactly one bouquet.

# Return the minimum number of days you need to wait to be able to make m
# bouquets from the garden. If it is impossible to make m bouquets return -1.

# Time Complexity: O(n log max(bloomDay)))
# Space Complexity: O(1)

class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        low = min(bloomDay)
        high = max(bloomDay)
        best_min = -1

        while low <= high:
            mid = low + (high - low) // 2
            streak = 0
            bouquets = 0

            for day in bloomDay:
                if day <= mid:
                    streak += 1
                else:
                    streak = 0

                if streak == k:
                    bouquets += 1
                    streak = 0

            if bouquets >= m:
                high = mid - 1
                best_min = mid
            else:
                low = mid + 1

        return best_min

soln = Solution()

bloomDay = [1, 10, 3, 10, 2]
m = 3
k = 1

print(soln.minDays(bloomDay, m, k))
