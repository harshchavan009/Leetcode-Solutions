
class Solution:
    def possiblyEquals(self, s1, s2):

        n, m = len(s1), len(s2)
        memo = {}

        def dfs(i, j, diff):

            key = (i, j, diff)

            if key in memo:
                return memo[key]

            if i == n and j == m:
                return diff == 0

            # Process digits in s1
            k = i
            num = 0

            while k < n and s1[k].isdigit() and k - i < 3:
                num = num * 10 + int(s1[k])

                if dfs(k + 1, j, diff + num):
                    memo[key] = True
                    return True

                k += 1

            # Process digits in s2
            k = j
            num = 0

            while k < m and s2[k].isdigit() and k - j < 3:
                num = num * 10 + int(s2[k])

                if dfs(i, k + 1, diff - num):
                    memo[key] = True
                    return True

                k += 1

            # s1 has extra unmatched characters
            if diff > 0:
                if j < m and s2[j].isalpha():
                    if dfs(i, j + 1, diff - 1):
                        memo[key] = True
                        return True

            # s2 has extra unmatched characters
            elif diff < 0:
                if i < n and s1[i].isalpha():
                    if dfs(i + 1, j, diff + 1):
                        memo[key] = True
                        return True

            # Both strings are balanced
            else:
                if (i < n and j < m and
                    s1[i].isalpha() and
                    s2[j].isalpha() and
                    s1[i] == s2[j]):

                    if dfs(i + 1, j + 1, 0):
                        memo[key] = True
                        return True

            memo[key] = False
            return False

        return dfs(0, 0, 0)
