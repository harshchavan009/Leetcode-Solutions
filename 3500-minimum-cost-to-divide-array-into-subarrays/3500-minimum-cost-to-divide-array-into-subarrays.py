
class Solution:
    def minimumCost(self, nums, cost, k):
        n = len(nums)
        INF = 10 ** 30

        p = [0] * (n + 1)
        q = [0] * (n + 1)

        for i in range(n):
            p[i + 1] = p[i] + nums[i]
            q[i + 1] = q[i] + cost[i]

        prev = [INF] * (n + 1)
        prev[0] = 0

        ans = INF

        for t in range(1, n + 1):
            curr = [INF] * (n + 1)

            hull = []
            head = 0

            for i in range(t, n + 1):

                x0 = i - 1

                if prev[x0] < INF:
                    m = -q[x0]
                    b = prev[x0]

                    while len(hull) - head >= 2:
                        m1, b1 = hull[-2]
                        m2, b2 = hull[-1]

                        if (b2 - b1) * (m2 - m) >= \
                           (b - b2) * (m1 - m2):
                            hull.pop()
                        else:
                            break

                    hull.append((m, b))

                x = p[i] + k * t

                while head + 1 < len(hull):
                    m1, b1 = hull[head]
                    m2, b2 = hull[head + 1]

                    if m2 * x + b2 <= m1 * x + b1:
                        head += 1
                    else:
                        break

                if head < len(hull):
                    m, b = hull[head]

                    curr[i] = x * q[i] + m * x + b

            prev = curr
            ans = min(ans, prev[n])

        return ans
