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
            vis[i][j] = 1
            while q:
                a,b = q.popleft()
                for v,h in itr:
                    av, bh = a+v,b+h
                    if av < 0 or av >= m or bh < 0 or bh >= n or vis[av][bh] or grid[av][bh]=="0":
                        continue
                    else:
                        q.append((av, bh))
                        vis[av][bh] = 1
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1" and not vis[i][j]:
                    ans += 1
                    bfs(i,j)
        return ans