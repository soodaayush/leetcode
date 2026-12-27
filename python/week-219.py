# https://leetcode.com/problems/maximum-candies-allocated-to-k-children/

# You are given a 0-indexed integer array candies. Each element in the array
# denotes a pile of candies of size candies[i]. You can divide each pile into
# any number of sub piles, but you cannot merge two piles together.

# You are also given an integer k. You should allocate piles of candies to k
# children such that each child gets the same number of candies. Each child
# can  be allocated candies from only one pile of candies and some piles of
# candies may go unused.

# Return the maximum number of candies each child can get.

# Time Complexity: O(n log(max(candies)))
# Space Complexity: O(1)

class Solution:
    def maximumCandies(self, candies: list[int], k: int) -> int:
        low = 1
        high = sum(candies) // k
        most_candies = 0

        while low <= high:
            mid = low + (high - low) // 2
            number_of_children = 0

            for pile in candies:
                number_of_children += pile // mid

            if number_of_children >= k:
                low = mid + 1
                most_candies = mid
            else:
                high = mid - 1

        return most_candies


soln = Solution()

candies = [4,7,5]
k = 16

print(soln.maximumCandies(candies, k))