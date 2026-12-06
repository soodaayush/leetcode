# https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/

# Given a string s and an integer k, return the maximum number of vowel letters
# in any substring of s with length k.

# Vowel letters in English are 'a', 'e', 'i', 'o', and 'u'.

# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = {"a", "e", "i", "o", "u"}
        vowel_count = 0
        max_vowels = 0

        left = 0

        for right in range(len(s)):
            if vowel_count == k:
                max_vowels = vowel_count
                break

            if s[right] in vowels:
                vowel_count += 1

            if (right - left) + 1 == k:
                max_vowels = max(vowel_count, max_vowels)

                if s[left] in vowels:
                    vowel_count -= 1

                left += 1

        return max_vowels

soln = Solution()

s = "abciiidef"
k = 3

print(soln.maxVowels(s, k))