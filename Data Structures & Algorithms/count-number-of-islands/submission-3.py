class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m = len(grid)
        n = len(grid[0])
        vis = [[0]*n for i in range(m)]
        q = deque()
        ans = 0
        itr = ((0,1),(0,-1),(-1,0),(1,0))
        def bfs(i,j):
            q.append((i,j))
            while q:
                a,b = q.popleft()
                vis[a][b] = 1
                for v,h in itr:
                    av, bh = a+v,b+h
                    if av < 0 or av >= m or bh < 0 or bh >= n or vis[av][bh] or grid[av][bh]=="0":
                        continue
                    else:
                        q.append((av, bh))
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1" and not vis[i][j]:
                    ans += 1
                    bfs(i,j)
        return ans