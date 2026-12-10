
from collections import deque

class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:

        row = len(grid)
        col = len(grid[0])

        if grid[0][0] == 1 or grid[row-1][col-1] == 1:
            return -1

        distance = [[float("inf") for _ in range(col)] for _ in range(row)]
        distance[0][0] = 1

        queue = deque()
        queue.append([1, 0, 0])

        directions = [
            (1,0), (-1,0), (0,1), (0,-1),
            (1,1), (-1,-1), (1,-1), (-1,1)
        ]

        while queue:
            dist, i, j = queue.popleft()

            if i == row-1 and j == col-1:
                return dist

            for x, y in directions:

                new_i, new_j = i+x, j+y

                if new_i < 0 or new_i >= row or new_j < 0 or new_j >= col:
                    continue

                if grid[new_i][new_j] == 1:
                    continue

                dist_travel = dist + 1

                if dist_travel < distance[new_i][new_j]:
                    distance[new_i][new_j] = dist_travel
                    queue.append([dist_travel, new_i, new_j])

        return -1
