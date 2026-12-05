# https://leetcode.com/problems/find-all-anagrams-in-a-string/

# Given two strings s and p, return an array of all the start indices of p's
# anagrams in s. You may return the answer in any order.

# Time Complexity: O(n)
# Space Complexity: O(1)

from collections import defaultdict

class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        freqs = defaultdict(int)
        window = defaultdict(int)
        indices = []

        p_len = len(p)

        left = 0

        for i in range(p_len):
            freqs[p[i]] += 1

        for right in range(len(s)):
            window[s[right]] += 1

            if (right - left) + 1 == p_len:
                valid = True

                for letter, freq in window.items():
                    if freq != freqs[letter]:
                        valid = False
                        break

                if valid:
                    indices.append(left)

                window[s[left]] -= 1
                left += 1

        return indices

soln = Solution()

s = "abacbabc"
p = "abc"

print(soln.findAnagrams(s, p))