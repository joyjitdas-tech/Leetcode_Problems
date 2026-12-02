class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        row = len(grid)
        col = len(grid[0])
        grid_copy = deepcopy(grid)
        fresh = 0
        queue = deque()
        
        for r in range(row):
            for c in range(col):
                if grid_copy[r][c]==2:
                    queue.append((r,c))
                elif grid_copy[r][c]==1:
                    fresh +=1

        minute = 0

        while len(queue) != 0 and fresh > 0:
            total_rot = len(queue)
            minute +=1
            for _ in range(total_rot):
                i,j = queue.popleft()

                for dx,dy in [(-1,0),(1,0),(0,-1),(0,1)]:
                    new_i,new_j= i+dx,j+dy
                    if new_i < 0 or new_i >= row or new_j < 0 or new_j >= col:
                        continue
                    if grid_copy[new_i][new_j] == 2 or  grid_copy[new_i][new_j] == 0:
                        continue
                    fresh -=1
                    grid_copy[new_i][new_j]=2
                    queue.append((new_i,new_j))
        if fresh > 0:
            return -1
        return minute