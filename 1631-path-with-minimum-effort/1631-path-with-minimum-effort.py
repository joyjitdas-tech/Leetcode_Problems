
import heapq

class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:

        row = len(heights)
        col = len(heights[0])

        distance = [[float("inf") for _ in range(col)] for _ in range(row)]

        distance[0][0] = 0

        p_queue = [(0, 0, 0)]

        directions = [(1,0), (-1,0), (0,1), (0,-1)]

        while p_queue:

            effort, i, j = heapq.heappop(p_queue)

            if i == row-1 and j == col-1:
                return effort

            if effort > distance[i][j]:
                continue

            for x, y in directions:

                new_i = i+x
                new_j = j+y

                if new_i < 0 or new_i >= row or new_j < 0 or new_j >= col:
                    continue

                edge_weight = abs(heights[i][j] - heights[new_i][new_j])

                new_effort = max(effort, edge_weight)

                if new_effort < distance[new_i][new_j]:

                    distance[new_i][new_j] = new_effort

                    heapq.heappush(p_queue, (new_effort, new_i, new_j))

        return 0
