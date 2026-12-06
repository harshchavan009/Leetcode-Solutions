
class Solution:
    def validArrangement(self, pairs):
        graph = {}
        degree = {}
        for start, end in pairs:
            graph.setdefault(start, []).append(end)

            degree[start] = degree.get(start, 0) + 1
            degree[end] = degree.get(end, 0) - 1

        start_node = pairs[0][0]

        for node in degree:
            if degree[node] == 1:
                start_node = node
                break
        stack = [start_node]
        path = []

        while stack:
            node = stack[-1]

            if graph.get(node):
                next_node = graph[node].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())

        path.reverse()

        result = []

        for i in range(len(path) - 1):
            result.append([path[i], path[i + 1]])

        return result
