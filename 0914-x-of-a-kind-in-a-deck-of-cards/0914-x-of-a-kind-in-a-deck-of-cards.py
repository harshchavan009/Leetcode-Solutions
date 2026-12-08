
class Solution:
    def hasGroupsSizeX(self, deck):

        # Count frequency of each card
        freq = {}

        for card in deck:
            freq[card] = freq.get(card, 0) + 1

        # Find GCD of all frequencies
        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a

        result = 0

        for count in freq.values():
            result = gcd(result, count)

        return result >= 2
