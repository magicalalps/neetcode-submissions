class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        vis = [[0]*n for i in range(m)]
        q = deque()
        ans = 0
        itr = ((0,1),(0,-1),(-1,0),(1,0))
        def bfs(i,j):
            area = 0
            q.append((i,j))
            vis[i][j] = 1
            while q:
                a,b = q.popleft()
                # print(a,b)
                # vis[a][b] = 1
                area += 1
                for v,h in itr:
                    av, bh = a+v,b+h
                    if av < 0 or av >= m or bh < 0 or bh >= n or vis[av][bh] or grid[av][bh]==0:
                        continue
                    else:
                        q.append((av, bh))
                        vis[av][bh] = 1

            return area
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1 and not vis[i][j]:
                    ans = max(ans, bfs(i,j))
        return ans