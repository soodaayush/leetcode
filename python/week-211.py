# https://leetcode.com/problems/number-of-changing-keys/

# You are given a 0-indexed string s typed by a user. Changing a key is defined
# as using a key different from the last used key. For example, s = "ab" has a
# change of a key while s = "bBBb" does not have any.

# Return the number of times the user had to change the key.

# Note: Modifiers like shift or caps lock won't be counted in changing the key
# that is if a user typed the letter 'a' and then the letter 'A' then it will
# not be considered as a changing of key.

# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def countKeyChanges(self, s: str) -> int:
        s = s.lower()
        count = 0

        for i, el in enumerate(s):
            if i - 1 >= 0 and el != s[i - 1]:
                count += 1

        return count


soln = Solution()

s = "aAbBcC"

print(soln.countKeyChanges(s))