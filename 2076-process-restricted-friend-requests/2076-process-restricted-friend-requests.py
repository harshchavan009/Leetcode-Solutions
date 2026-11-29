
class Solution:
    def find(self, parent, x):
        if parent[x] != x:
            parent[x] = self.find(parent, parent[x])
        return parent[x]

    def friendRequests(self, n, restrictions, requests):
        parent = list(range(n))
        size = [1] * n

        result = []

        for u, v in requests:
            ru = self.find(parent, u)
            rv = self.find(parent, v)

            # Already in the same group
            if ru == rv:
                result.append(True)
                continue

            blocked = False

            # Check whether merging violates a restriction
            for x, y in restrictions:
                rx = self.find(parent, x)
                ry = self.find(parent, y)

                if (rx == ru and ry == rv) or (rx == rv and ry == ru):
                    blocked = True
                    break

            if blocked:
                result.append(False)
            else:
                # Merge the two groups
                if size[ru] < size[rv]:
                    ru, rv = rv, ru

                parent[rv] = ru
                size[ru] += size[rv]

                result.append(True)

        return result
