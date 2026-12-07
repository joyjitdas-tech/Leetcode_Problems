from collections import deque

class Solution:

    def bfs(self, i, j, row, col, visited, grid):

        queue = deque()
        queue.append((i, j))
        visited[i][j] = 1

        while queue:

            i, j = queue.popleft()

            for x, y in [(1,0), (-1,0), (0,1), (0,-1)]:

                new_i, new_j = i+x, j+y

                if new_i < 0 or new_i >= row or new_j < 0 or new_j >= col:
                    continue

                if grid[new_i][new_j] == "1" and visited[new_i][new_j] == 0:

                    visited[new_i][new_j] = 1
                    queue.append((new_i, new_j))


    def numIslands(self, grid: List[List[str]]) -> int:

        row = len(grid)
        col = len(grid[0])

        visited = [[0 for _ in range(col)] for _ in range(row)]

        count = 0

        for r in range(row):
            for c in range(col):

                if grid[r][c] == "1" and visited[r][c] == 0:

                    count += 1
                    self.bfs(r, c, row, col, visited, grid)

        return count