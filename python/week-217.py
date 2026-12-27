# https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/

# A conveyor belt has packages that must be shipped from one port to another
# within days days.

# The ith package on the conveyor belt has a weight of weights[i]. Each day,
# we load the ship with packages on the conveyor belt (in the order given by
# weights). We may not load more weight than the maximum weight capacity of
# the ship.

# Return the least weight capacity of the ship that will result in all the
# packages on the conveyor belt being shipped within days days.

# Time Complexity: O(n log S), S = sum of all elements
# Space Complexity: O(1)

class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        low = max(weights)
        high = sum(weights)
        best_weight = 0

        while low <= high:
            mid = low + (high - low) // 2
            max_weight = mid
            day_count = 1

            for i in weights:
                max_weight -= i

                if max_weight < 0:
                    day_count += 1
                    max_weight = mid - i

            if day_count <= days:
                high = mid - 1
                best_weight = mid
            elif day_count > days:
                low = mid + 1

        return best_weight

soln = Solution()

weights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
days = 5

print(soln.shipWithinDays(weights, days))