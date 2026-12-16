class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        q = collections.deque() #rotten queue
        move = ((0,1),(0,-1),(1,0),(-1,0))
        fresh = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    q.append((i,j,0))
                if grid[i][j] == 1:
                    fresh += 1

        def bfs(q, fresh):
            time = 0
            while q:
                i,j,t = q.popleft()
                for a,b in move:
                    ia,jb = i+a, j+b
                    if ia<0 or ia>=m or jb<0 or jb>=n or grid[ia][jb]!=1:
                        continue
                    else:
                        grid[ia][jb]=2
                        q.append((ia,jb,t+1))
                        fresh -= 1
                time = max(time,t)
                print(time)
            if fresh > 0:
                return -1
            else:
                return time 
        return bfs(q,fresh)
                    