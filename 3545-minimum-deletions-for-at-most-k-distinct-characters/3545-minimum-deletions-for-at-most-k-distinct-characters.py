
class Solution:
    def minDeletion(self, s, k):
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        frequencies = list(freq.values())

        frequencies.sort()

        remove = len(frequencies) - k
        deletions = 0

        for i in range(remove):
            deletions += frequencies[i]

        return deletions
