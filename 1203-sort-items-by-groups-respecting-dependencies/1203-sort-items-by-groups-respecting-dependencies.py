
class Solution:
    def sortItems(self, n, m, group, beforeItems):

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        group_graph = [[] for _ in range(m)]
        item_graph = [[] for _ in range(n)]

        group_indegree = [0] * m
        item_indegree = [0] * n

        for i in range(n):
            for prev in beforeItems[i]:

                if group[prev] == group[i]:
            
                    item_graph[prev].append(i)
                    item_indegree[i] += 1

                else:
                 
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        def topo_sort(graph, indegree):
            queue = []

            for i in range(len(graph)):
                if indegree[i] == 0:
                    queue.append(i)

            order = []
            index = 0

            while index < len(queue):
                node = queue[index]
                index += 1

                order.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            return order

     
        item_order = topo_sort(item_graph, item_indegree)

        if len(item_order) != n:
            return []

        group_order = topo_sort(group_graph, group_indegree)

        if len(group_order) != m:
            return []

    
        grouped_items = [[] for _ in range(m)]

        for item in item_order:
            grouped_items[group[item]].append(item)

        result = []

        for g in group_order:
            result.extend(grouped_items[g])

        return result
