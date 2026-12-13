
class Solution:
    def replaceDigits(self, s):
        chars = list(s)

        for i in range(1, len(s), 2):
            shift = int(s[i])
            chars[i] = chr(ord(s[i - 1]) + shift)

        return ''.join(chars)
