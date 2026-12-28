
class Solution:
    def minLights(self, lights):

        n = len(lights)
        diff = [0] * (n + 1)
        for i in range(n):

            v = lights[i]

            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)

                diff[left] += 1
                diff[right + 1] -= 1
        active = 0
        gap = 0
        ans = 0

        for i in range(n):

            active += diff[i]

            if active == 0:
                gap += 1

            else:
                ans += (gap + 2) // 3
                gap = 0
        ans += (gap + 2) // 3

        return ans
