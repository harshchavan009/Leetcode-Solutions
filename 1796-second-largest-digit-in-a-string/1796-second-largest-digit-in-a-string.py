
class Solution:
    def secondHighest(self, s):
        digits = set()
        for ch in s:
            if ch.isdigit():
                digits.add(int(ch))
        if len(digits) < 2:
            return -1
        digits = sorted(digits)
        return digits[-2]
