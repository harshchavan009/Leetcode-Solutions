
class Solution:

    def gcd(self, a, b):
        while b:
            a, b = b, a % b
        return a

    def lcm(self, a, b):
        return (a // self.gcd(a, b)) * b

    def nthUglyNumber(self, n, a, b, c):

        ab = self.lcm(a, b)
        ac = self.lcm(a, c)
        bc = self.lcm(b, c)
        abc = self.lcm(ab, c)

        # Count numbers divisible by a, b, or c
        def count(x):
            return (x // a + x // b + x // c
                    - x // ab - x // ac - x // bc
                    + x // abc)

        # Binary search
        left = 1
        right = 2000000000

        while left < right:
            mid = (left + right) // 2

            if count(mid) >= n:
                right = mid
            else:
                left = mid + 1

        return left
