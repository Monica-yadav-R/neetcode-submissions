class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        preMap = {i: [] for i in range(n)}

        # Build an undirected graph
        for a, b in edges:
            preMap[a].append(b)
            preMap[b].append(a)

        visit = set()
        count = 0

        def dfs(node):
            if node in visit:
                return

            visit.add(node)

            for i in preMap[node]:
                dfs(i)

        for i in range(n):
            if i not in visit:
                count += 1
                dfs(i)

        return count