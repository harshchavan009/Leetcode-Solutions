
class Solution:
    def minimumAverageDifference(self, nums):
        n = len(nums)
        total = sum(nums)

        prefix = 0
        min_diff = float('inf')
        result = 0

        for i in range(n):
            prefix += nums[i]

            left_avg = prefix // (i + 1)

            right_count = n - i - 1

            if right_count == 0:
                right_avg = 0
            else:
                right_avg = (total - prefix) // right_count

            diff = abs(left_avg - right_avg)

            if diff < min_diff:
                min_diff = diff
                result = i

        return result
