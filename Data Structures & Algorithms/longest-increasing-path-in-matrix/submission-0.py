
class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:

        rows = len(matrix)
        cols = len(matrix[0])

        dp = [[0] * cols for _ in range(rows)]

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        def dfs(r, c):

            if dp[r][c] != 0:
                return dp[r][c]

            dp[r][c] = 1

            for dr, dc in directions:

                nr = r + dr
                nc = c + dc

                if (0 <= nr < rows and
                    0 <= nc < cols and
                    matrix[nr][nc] > matrix[r][c]):

                    dp[r][c] = max(
                        dp[r][c],
                        1 + dfs(nr, nc)
                    )

            return dp[r][c]

        result = 0

        for r in range(rows):
            for c in range(cols):
                result = max(result, dfs(r, c))

        return result
