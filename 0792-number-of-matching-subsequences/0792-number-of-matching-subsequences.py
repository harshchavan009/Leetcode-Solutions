
class Solution:
    def numMatchingSubseq(self, s, words):
        buckets = [[] for _ in range(26)]

        # Put each word into the bucket of its first character
        for word in words:
            buckets[ord(word[0]) - ord('a')].append((word, 0))

        ans = 0

        # Process each character of s
        for ch in s:
            idx = ord(ch) - ord('a')

            # Process only words waiting for this character
            waiting = buckets[idx]
            buckets[idx] = []

            for word, pos in waiting:
                pos += 1

                if pos == len(word):
                    ans += 1
                else:
                    next_idx = ord(word[pos]) - ord('a')
                    buckets[next_idx].append((word, pos))

        return ans
