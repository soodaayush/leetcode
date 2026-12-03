# https://leetcode.com/problems/fruit-into-baskets/

# You are visiting a farm that has a single row of fruit trees arranged from
# left to right. The trees are represented by an integer array fruits where
# fruits[i] is the type of fruit the ith tree produces.

# You want to collect as much fruit as possible. However, the owner has some
# strict rules that you must follow:

# - You only have two baskets, and each basket can only hold a single type of
# fruit. There is no limit on the amount of fruit each basket can hold.

# - Starting from any tree of your choice, you must pick exactly one fruit from
# every tree (including the start tree) while moving to the right. The picked
# fruits must fit in one of your baskets.

# - Once you reach a tree with fruit that cannot fit in your baskets, you must
# stop.

# Given the integer array fruits, return the maximum number of fruits you can
# pick.

# Time Complexity: O(n)
# Space Complexity: O(1)

from collections import defaultdict

class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        window = defaultdict(int)

        right = 0
        left = 0

        max_fruits = 0

        while right < len(fruits):
            window[fruits[right]] += 1

            if len(window) > 2:
                window[fruits[left]] -= 1

                if window[fruits[left]] == 0:
                    del window[fruits[left]]

                left += 1

            max_fruits = max(max_fruits, (right - left) + 1)
            right += 1

        return max_fruits


soln = Solution()

fruits = [1,2,1]

print(soln.totalFruit(fruits))