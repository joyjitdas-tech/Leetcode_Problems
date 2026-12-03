class Solution:
    def dfs(self,i,j,image,color,i_color,row,col):
        if i< 0 or i >= row or j <0 or j >= col:
            return
        if image[i][j] == color or image[i][j] != i_color:
            return
        image[i][j] = color
        self.dfs(i-1,j,image,color,i_color,row,col)
        self.dfs(i+1,j,image,color,i_color,row,col)
        self.dfs(i,j-1,image,color,i_color,row,col)
        self.dfs(i,j+1,image,color,i_color,row,col)
        return image
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        if image[sr][sc] == color:
            return image
        row = len(image)
        col = len(image[0])
        image_copy = deepcopy(image)
        initial_color = image[sr][sc]
        self.dfs(sr,sc,image_copy,color,initial_color,row,col)

        return image_copy