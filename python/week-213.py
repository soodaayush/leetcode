# https://leetcode.com/problems/find-the-length-of-the-longest-common-prefix/

# You are given two arrays with positive integers arr1 and arr2.

# A prefix of a positive integer is an integer formed by one or more of its
# digits, starting from its leftmost digit. For example, 123 is a prefix of
# the integer 12345, while 234 is not.

# A common prefix of two integers a and b is an integer c, such that c is a
# prefix of both a and b. For example, 5655359 and 56554 have common prefixes
# 565 and 5655 while 1223 and 43456 do not have a common prefix.

# You need to find the length of the longest common prefix between all pairs of
# integers (x, y) such that x belongs to arr1 and y belongs to arr2.

# Return the length of the longest common prefix among all pairs. If no common
# prefix exists among them, return 0.

# Time Complexity: O((n + m) * d)
# Space Complexity: O((n + m) * d)

class Solution:
    def longestCommonPrefix(self, arr1: List[int], arr2: List[int]) -> int:
        arr1_prefixes = set()
        arr2_prefixes = set()

        for i in arr1:
            num = i

            while num > 0:
                arr1_prefixes.add(num)
                num //= 10

        for i in arr2:
            num = i

            while num > 0:
                arr2_prefixes.add(num)
                num //= 10

        intersection = arr1_prefixes.intersection(arr2_prefixes)

        if len(intersection) > 0:
            return len(str(max(intersection)))
        else:
            return 0

soln = Solution()

arr1 = [1, 10, 100]
arr2 = [1000]

print(soln.longestCommonPrefix(arr1, arr2))