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