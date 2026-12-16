class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        m = len(grid[0])
        n = len(grid)
        vis = [[0]*m for i in range(n)]
        x = ((0,1),(0,-1),(1,0),(-1,0))
        def dfs(i,j):
            peri = 0
            for r,c in x:
                if i+r < 0 or j+c < 0 or i+r >= n or j+c >= m or grid[i+r][j+c] == 0:
                    peri += 1
                else:
                    if not vis[i+r][j+c]:
                        vis[i+r][j+c] = 1
                        peri += dfs(i+r, j+c)
            return peri
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    vis[i][j] = 1
                    return dfs(i,j)