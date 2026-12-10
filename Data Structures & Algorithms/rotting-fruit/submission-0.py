from typing import List
import collections

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        q = collections.deque()
        fresh = 0
        count_mins = 0

        # Find all rotten and fresh oranges
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1

        # BFS
        while q and fresh > 0:
            for _ in range(len(q)):
                r, c = q.popleft()

                directions = [
                    (r + 1, c),
                    (r - 1, c),
                    (r, c + 1),
                    (r, c - 1)
                ]

                for nr, nc in directions:
                    if (0 <= nr < ROWS and 
                        0 <= nc < COLS and 
                        grid[nr][nc] == 1):

                        grid[nr][nc] = 2
                        fresh -= 1
                        q.append((nr, nc))

            count_mins += 1

        return count_mins if fresh == 0 else -1