
class Solution:

    def find(self, parent, x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)

        parent = list(range(n))
        size = [1] * n

        # Connect indices using Union Find
        for a, b in pairs:
            rootA = self.find(parent, a)
            rootB = self.find(parent, b)

            if rootA != rootB:
                if size[rootA] < size[rootB]:
                    rootA, rootB = rootB, rootA

                parent[rootB] = rootA
                size[rootA] += size[rootB]

        # Group indices belonging to the same component
        groups = {}

        for i in range(n):
            root = self.find(parent, i)

            if root not in groups:
                groups[root] = []

            groups[root].append(i)

        # Sort characters inside each component
        ans = list(s)

        for indices in groups.values():
            chars = sorted(s[i] for i in indices)

            for i, ch in zip(indices, chars):
                ans[i] = ch

        return ''.join(ans)
