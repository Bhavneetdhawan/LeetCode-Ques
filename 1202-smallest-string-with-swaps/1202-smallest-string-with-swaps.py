class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        """
        :type s: str
        :type pairs: List[List[int]]
        :rtype: str
        """
        parent = list(range(len(s)))
        rank = [0] * len(s)

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            rootX = find(x)
            rootY = find(y)

            if rootX != rootY:
                if rank[rootX] < rank[rootY]:
                    parent[rootX] = rootY
                elif rank[rootX] > rank[rootY]:
                    parent[rootY] = rootX
                else:
                    parent[rootY] = rootX
                    rank[rootX] += 1

        # Connect indices that can be swapped
        for a, b in pairs:
            union(a, b)

        # Group characters by connected component
        groups = {}

        for i in range(len(s)):
            root = find(i)
            if root not in groups:
                groups[root] = []
            groups[root].append(s[i])

        # Sort characters in each component
        for root in groups:
            groups[root].sort(reverse=True)

        # Construct lexicographically smallest string
        result = []

        for i in range(len(s)):
            root = find(i)
            result.append(groups[root].pop())

        return "".join(result)
