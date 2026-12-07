# https://leetcode.com/problems/maximize-the-confusion-of-an-exam/

# A teacher is writing a test with n true/false questions, with 'T' denoting
# true and 'F' denoting false. He wants to confuse the students by maximizing
# the number of consecutive questions with the same answer (multiple trues or
# multiple falses in a row).

# You are given a string answerKey, where answerKey[i] is the original answer
# to the ith question. In addition, you are given an integer k, the maximum
# number of times you may perform the following operation:

# Change the answer key for any question to 'T' or 'F' (i.e., set answerKey[i]
# to 'T' or 'F').

# Return the maximum number of consecutive 'T's or 'F's in the answer key after
# performing the operation at most k times.

# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def maxConsecutiveAnswers(self, answerKey: str, k: int) -> int:
        left = 0
        f_count = 0
        t_count = 0
        max_window_f = 0
        max_window_t = 0

        for right in range(len(answerKey)):
            if answerKey[right] == "F":
                f_count += 1

            if f_count > k:
                while f_count > k:
                    if answerKey[left] == "F":
                        f_count -= 1

                    left += 1

            max_window_f = max(max_window_f, (right - left) + 1)

        left = 0

        for right in range(len(answerKey)):
            if answerKey[right] == "T":
                t_count += 1

            if t_count > k:
                while t_count > k:
                    if answerKey[left] == "T":
                        t_count -= 1

                    left += 1

            max_window_t = max(max_window_t, (right - left) + 1)

        return max(max_window_t, max_window_f)

soln = Solution()

answerKey = "TFFT"
k = 1

print(soln.maxConsecutiveAnswers(answerKey, k))