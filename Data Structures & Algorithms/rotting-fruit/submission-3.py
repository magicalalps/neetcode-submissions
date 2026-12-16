class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid or not grid[0]:
            return -1
        m = len(grid)
        n = len(grid[0])
        vis = [[0]*n for _ in range(m)]
        q = deque() #rotten queue
        move = ((0,1),(0,-1),(1,0),(-1,0))
        fresh = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2 and vis[i][j] == 0:
                    q.append((i,j,0))
                    vis[i][j] = 1
                if grid[i][j] == 1:
                    fresh += 1

        def bfs(q, vis, fresh):
            time = 0
            while q:
                i,j,t = q.popleft()
                for a,b in move:
                    ia,jb = i+a, j+b
                    if ia<0 or ia>=m or jb<0 or jb>=n or grid[ia][jb]!=1 or vis[ia][jb]==1:
                        continue
                    else:
                        grid[ia][jb]=2
                        q.append((ia,jb,t+1))
                        vis[ia][jb]==1
                        fresh -= 1
                time = max(time,t)
                print(time)
            if fresh > 0:
                return -1
            else:
                return time 
        return bfs(q,vis,fresh)
                    