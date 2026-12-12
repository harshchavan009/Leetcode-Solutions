
class Solution:
    def maxProduct(self, nums):
        first = 0
        second = 0
        for num in nums:
            x = abs(num)

            if x >= first:
                second = first
                first = x

            elif x > second:
                second = x
        return first * second * 100000
