
class Solution:
    def maxProfit(self, n, edges, score):
        if all(x == score[0] for x in score):
            return score[0] * n * (n + 1) // 2
        if not edges:
            arr = sorted(score)
            return sum((i + 1) * arr[i] for i in range(n))
        adj = [[] for _ in range(n)]
        indegree = [0] * n

        for u, v in edges:
            adj[u].append(v)
            indegree[v] += 1

        # Check whether topological order is unique
        degree = indegree[:]
        available = 0

        for i in range(n):
            if degree[i] == 0:
                available |= (1 << i)

        order = []
        unique = True

        while available:

            if available & (available - 1):
                unique = False
                break

            bit = available & -available
            available ^= bit

            u = bit.bit_length() - 1
            order.append(u)

            for v in adj[u]:
                degree[v] -= 1

                if degree[v] == 0:
                    available |= (1 << v)

        if unique and len(order) == n:
            return sum(
                score[u] * (i + 1)
                for i, u in enumerate(order)
            )
        memo = {}
        full = (1 << n) - 1

        available = 0

        for i in range(n):
            if indegree[i] == 0:
                available |= (1 << i)

        def dfs(mask, available, pos):

            if mask == full:
                return 0

            if mask in memo:
                return memo[mask]

            best = 0
            bits = available

            while bits:

                bit = bits & -bits
                bits ^= bit

                u = bit.bit_length() - 1

                next_available = available ^ bit
                for v in adj[u]:
                    indegree[v] -= 1

                    if indegree[v] == 0:
                        next_available |= (1 << v)

                profit = score[u] * pos

                result = profit + dfs(
                    mask | bit,
                    next_available,
                    pos + 1
                )

                best = max(best, result)
                for v in adj[u]:
                    indegree[v] += 1

            memo[mask] = best
            return best

        return dfs(0, available, 1)
