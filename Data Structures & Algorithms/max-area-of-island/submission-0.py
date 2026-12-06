
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0

        Rows, Cols = len(grid), len(grid[0])
        visit = set()
        max_area = 0

        def bfs(r, c):
            q = collections.deque()
            q.append((r, c))
            visit.add((r, c))

            area = 1

            while q:
                row, col = q.popleft()

                directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

                for dr, dc in directions:
                    nr, nc = row + dr, col + dc

                    if (0 <= nr < Rows and
                        0 <= nc < Cols and
                        grid[nr][nc] == 1 and
                        (nr, nc) not in visit):

                        q.append((nr, nc))
                        visit.add((nr, nc))
                        area += 1

            return area

        for r in range(Rows):
            for c in range(Cols):
                if grid[r][c] == 1 and (r, c) not in visit:
                    area = bfs(r, c)
                    max_area = max(max_area, area)

        return max_area
