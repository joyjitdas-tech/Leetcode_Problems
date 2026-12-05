
class Solution:
    def dfs(self, i, j, board, visited, row, col):

        if i < 0 or i >= row or j < 0 or j >= col:
            return

        if board[i][j] == "O" and visited[i][j] == 0:

            visited[i][j] = 1

            self.dfs(i+1, j, board, visited, row, col)
            self.dfs(i-1, j, board, visited, row, col)
            self.dfs(i, j+1, board, visited, row, col)
            self.dfs(i, j-1, board, visited, row, col)

    def solve(self, board: list[list[str]]) -> None:

        row = len(board)
        col = len(board[0])

        visited = [[0 for _ in range(col)] for _ in range(row)]

        for r in range(row):
            for c in range(col):

                if r == 0 or r == row-1 or c == 0 or c == col-1:

                    if board[r][c] == "O" and visited[r][c] == 0:
                        self.dfs(r, c, board, visited, row, col)

        for r in range(row):
            for c in range(col):

                if board[r][c] == "O" and visited[r][c] == 0:
                    board[r][c] = "X"
