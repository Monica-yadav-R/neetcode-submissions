
class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        output = []
        curr = [["."] * n for _ in range(n)]

        cols = set()
        main_diag = set()
        anti_diag = set()

        def place_queens(r):
            if r == n:
                output.append(["".join(row) for row in curr])
                return

            for c in range(n):

                if (c in cols or
                    (r - c) in main_diag or
                    (r + c) in anti_diag):
                    continue

                # Place queen
                curr[r][c] = "Q"
                cols.add(c)
                main_diag.add(r - c)
                anti_diag.add(r + c)

                # Move to next row
                place_queens(r + 1)

                # Backtrack
                curr[r][c] = "."
                cols.remove(c)
                main_diag.remove(r - c)
                anti_diag.remove(r + c)

        place_queens(0)

        return output

# Time complexity: \(O(N! \times N)\) as a commonly used upper-bound estimate, including board copying for solutions.

# Auxiliary space: \(O(N^2)\) for the board, plus \(O(N)\) recursion and tracking sets.

 
