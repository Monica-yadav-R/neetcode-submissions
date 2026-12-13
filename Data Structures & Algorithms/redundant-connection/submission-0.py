class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        n = len(edges)
        preMap = {i: [] for i in range(1, n + 1)}

        def dfs(node, target, visit):
            if node == target:
                return True

            if node in visit:
                return False

            visit.add(node)

            for nei in preMap[node]:
                if dfs(nei, target, visit):
                    return True

            return False

        for u, v in edges:

            visit = set()

            if dfs(u, v, visit):
                return [u, v]

            preMap[u].append(v)
            preMap[v].append(u)

        return []