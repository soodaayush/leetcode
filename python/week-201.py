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