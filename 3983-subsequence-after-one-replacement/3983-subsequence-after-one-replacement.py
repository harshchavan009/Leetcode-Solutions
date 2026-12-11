
class Solution(object):
    def canMakeSubsequence(self, s, t):
        n = len(s)
        m = len(t)

        if n > m:
            return False

        # Store earliest positions for matching prefixes
        prefix = [m + 1] * (n + 1)
        prefix[0] = 0

        j = 0

        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1

            if j == m:
                break

            j += 1
            prefix[i + 1] = j

        # Store latest positions for matching suffixes
        suffix = [-1] * (n + 1)
        suffix[n] = m

        j = m - 1

        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1

            if j < 0:
                break

            suffix[i] = j
            j -= 1

        # Check whether one character can be replaced
        for i in range(n):
            if prefix[i] < suffix[i + 1]:
                return True

        return False
