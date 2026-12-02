# https://leetcode.com/problems/permutation-in-string/

# Given two strings s1 and s2, return true if s2 contains a permutation of s1,
# or false otherwise.

# In other words, return true if one of s1's permutations is the substring of
# s2.

# Time Complexity: O(n x m)
# Space Complexity: O(1)

from collections import defaultdict

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_freq = defaultdict(int)
        window = defaultdict(int)

        s1_len = len(s1)
        s2_len = len(s2)

        if s1_len > s2_len:
            return False

        i = 0

        while i < s1_len:
            s1_freq[s1[i]] += 1
            i += 1

        right = 0
        left = 0

        while right < s2_len:
            window[s2[right]] += 1

            if (right - left) + 1 == s1_len:
                valid = True

                for letter, freq in window.items():
                    if freq != s1_freq[letter]:
                        valid = False
                        break

                if valid:
                    return True
                else:
                    window[s2[left]] -= 1
                    left += 1

            right += 1

        return False

soln = Solution()

s1 = "ab"
s2 = "eidbaooo"

print(soln.checkInclusion(s1, s2))