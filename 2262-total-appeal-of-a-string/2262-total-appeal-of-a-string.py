
class Solution:
    def appealSum(self, s):

        n = len(s)
        last = [-1] * 26
        result = 0

        for i in range(n):

            index = ord(s[i]) - ord('a')
            result += (i - last[index]) * (n - i)

            last[index] = i

        return result
