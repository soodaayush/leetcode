# https://leetcode.com/problems/minimum-time-to-repair-cars/

# You are given an integer array ranks representing the ranks of some
# mechanics. ranks_i is the rank of the ith mechanic. A mechanic with a rank
# r can repair n cars in r * n2 minutes.

# You are also given an integer cars representing the total number of cars
# waiting in the garage to be repaired.

# Return the minimum time taken to repair all the cars.

# Note: All the mechanics can repair the cars simultaneously.

# Time Complexity: O(n log(min(ranks) * cars^2))
# Space Complexity: O(1)

import math

class Solution:
    def repairCars(self, ranks: list[int], cars: int) -> int:
        low = 1
        high = min(ranks) * cars * cars
        min_time = high

        while low <= high:
            mid = low + (high - low) // 2
            n = 0

            for rank in ranks:
                n += math.isqrt(mid // rank)

            if n >= cars:
                min_time = mid
                high = mid - 1
            else:
                low = mid + 1

        return min_time


soln = Solution()

ranks = [4, 2, 3, 1]
cars = 10

print(soln.repairCars(ranks, cars))