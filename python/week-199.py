# https://leetcode.com/problems/longest-repeating-character-replacement/

# You are given a string s and an integer k. You can choose any character of
# the string and change it to any other uppercase English character. You can
# perform this operation at most k times.

# Return the length of the longest substring containing the same letter you can
# get after performing the above operations.

# Time Complexity: O(n)
# Space Complexity: O(1)

from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = defaultdict(int)

        left = 0
        score = 0
        max_count = 0

        for right in range(len(s)):
            counts[s[right]] += 1

            # Instead of constantly calling max(counts.values()), just keep
            # a running maximum frequency
            if counts[s[right]] > max_count:
                max_count = counts[s[right]]

            if ((right - left) + 1) - max_count > k:
                if ((right - left) + 1) - max_count > k:
                    counts[s[left]] -= 1
                    left += 1

            score = max(score, (right - left) + 1)

        return score

soln = Solution()

s = "ABAB"
k = 2

print(soln.characterReplacement(s, k))