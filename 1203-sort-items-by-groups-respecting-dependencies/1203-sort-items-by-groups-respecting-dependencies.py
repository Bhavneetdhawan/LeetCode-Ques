class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        """
        :type n: int
        :type m: int
        :type group: List[int]
        :type beforeItems: List[List[int]]
        :rtype: List[int]
        """
        from collections import defaultdict, deque

        # Assign unique groups to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create graphs
        groupGraph = defaultdict(list)
        itemGraph = defaultdict(list)

        groupIndegree = [0] * m
        itemIndegree = [0] * n

        # Build dependency graphs
        for i in range(n):
            for prev in beforeItems[i]:

                # Item dependency
                itemGraph[prev].append(i)
                itemIndegree[i] += 1

                # Group dependency
                if group[prev] != group[i]:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        # Topological sort function
        def topoSort(graph, indegree, size):
            q = deque()

            for i in range(size):
                if indegree[i] == 0:
                    q.append(i)

            result = []

            while q:
                node = q.popleft()
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            if len(result) == size:
                return result

            return []

        # Sort groups
        groupOrder = topoSort(groupGraph, groupIndegree, m)

        if not groupOrder:
            return []

        # Sort items
        itemOrder = topoSort(itemGraph, itemIndegree, n)

        if not itemOrder:
            return []

        # Group items according to their sorted order
        groupItems = defaultdict(list)

        for item in itemOrder:
            groupItems[group[item]].append(item)

        # Construct final answer
        answer = []

        for g in groupOrder:
            answer.extend(groupItems[g])

        return answer
