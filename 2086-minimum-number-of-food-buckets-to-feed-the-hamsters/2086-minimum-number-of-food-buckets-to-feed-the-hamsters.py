
class Solution:
    def minimumBuckets(self, hamsters):
        arr = list(hamsters)
        n = len(arr)
        count = 0

        for i in range(n):
            if arr[i] == 'H':

                if i > 0 and arr[i - 1] == 'B':
                    continue
                if i + 1 < n and arr[i + 1] == '.':
                    arr[i + 1] = 'B'
                    count += 1
                elif i > 0 and arr[i - 1] == '.':
                    arr[i - 1] = 'B'
                    count += 1
                else:
                    return -1

        return count
