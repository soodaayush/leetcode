# https://leetcode.com/problems/minimized-maximum-of-products-distributed-to-any-store/

# You are given an integer n indicating there are n specialty retail stores.
# There are m product types of varying amounts, which are given as a
# 0-indexed  integer array quantities, where quantities[i] represents the
# number of products of the ith product type.

# You need to distribute all products to the retail stores following these
# rules:
# A store can only be given at most one product type but can be given any
# amount of it.
# After distribution, each store will have been given some number of products
# (possibly 0). Let x represent the maximum number of products given to any
# store. You want x to be as small as possible, i.e., you want to minimize
# the maximum number of products that are given to any store.

# Return the minimum possible x.

# Time Complexity: O(m log(max(quantities)))
# Space Complexity: O(1)

import math

class Solution:
    def minimizedMaximum(self, n: int, quantities: list[int]) -> int:
        low = 1
        high = max(quantities)

        best_min = 0

        while low <= high:
            mid = low + (high - low) // 2
            stores = 0

            for i in quantities:
                stores += math.ceil(i / mid)

            if stores <= n:
                best_min = mid
                high = mid - 1
            else:
                low = mid + 1

        return best_min


soln = Solution()

n = 6
quantities = [11, 6]

print(soln.minimizedMaximum(n, quantities))
