
class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        dp = [[-1] * (len(t) + 1) for _ in range(len(s) + 1)]

        def dfs(r, c):

            # Base cases
            if c == 0:
                return 1

            if r == 0:
                return 0

            if dp[r][c] != -1:
                return dp[r][c]

            # Characters do not match
            if s[r - 1] != t[c - 1]:
                dp[r][c] = dfs(r - 1, c)

            # Characters match
            else:
                dp[r][c] = (
                    dfs(r - 1, c) +
                    dfs(r - 1, c - 1)
                )

            return dp[r][c]

        return dfs(len(s), len(t))
