
class Solution:
    def countPyramids(self, grid):
        m = len(grid)
        n = len(grid[0])

        def count(rows):
            prev = [0] * n
            ans = 0

            for r in rows:
                curr = [0] * n

                for c in range(n):
                    if grid[r][c] == 1:

                        left = prev[c - 1] if c > 0 else 0
                        right = prev[c + 1] if c < n - 1 else 0

                        curr[c] = 1 + min(
                            left,
                            prev[c],
                            right
                        )

                        ans += curr[c] - 1

                prev = curr

            return ans

        normal = count(range(m - 1, -1, -1))

        inverse = count(range(m))

        return normal + inverse
