# https://leetcode.com/problems/successful-pairs-of-spells-and-potions/

# You are given two positive integer arrays spells and potions, of length n
# and m respectively, where spells[i] represents the strength of the ith
# spell and potions[j] represents the strength of the jth potion.

# You are also given an integer success. A spell and potion pair is
# considered successful if the product of their strengths is at least success.

# Return an integer array pairs of length n where pairs[i] is the number of
# potions that will form a successful pair with the ith spell.

# Time Complexity: O((n+m) log m), n = len(spells), m = len(potions)
# Space Complexity: O(m)

class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int],
                        success: int) -> list[int]:
        potions.sort()

        pairs = []
        potions_len = len(potions)

        for spell in spells:
            low = 0
            high = potions_len - 1
            best_idx = potions_len

            while low <= high:
                mid = low + (high - low) // 2

                if spell * potions[mid] >= success:
                    high = mid - 1
                    best_idx = mid
                else:
                    low = mid + 1

            pairs.append(potions_len - best_idx)

        return pairs



soln = Solution()

spells = [5, 1, 3]
potions = [1, 2, 3, 4, 5]
success = 7

print(soln.successfulPairs(spells, potions, success))
