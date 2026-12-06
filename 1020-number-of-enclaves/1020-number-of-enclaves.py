
class Solution:
    def numEnclaves(self, grid: list[list[int]]) -> int:
        row = len(grid)
        col = len(grid[0])

        visited = [[0 for _ in range(col)] for _ in range(row)]
        queue = deque()

        # Add all boundary land cells
        for r in range(row):
            for c in range(col):
                if (r == 0 or c == 0 or r == row - 1 or c == col - 1) and grid[r][c] == 1:
                    queue.append((r, c))
                    visited[r][c] = 1

        
        while queue:
            i, j = queue.popleft()

            for x, y in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                new_x = i + x
                new_y = j + y

                if new_x < 0 or new_x >= row or new_y < 0 or new_y >= col:
                    continue

                if grid[new_x][new_y] == 1 and visited[new_x][new_y] == 0:
                    queue.append((new_x, new_y))
                    visited[new_x][new_y] = 1

       
        count = 0

        for r in range(row):
            for c in range(col):
                if grid[r][c] == 1 and visited[r][c] == 0:
                    count += 1

        return count
