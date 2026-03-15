class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        q = deque()
        directions = [(-1, 0), (0, -1), (1, 0), (0, 1)]


        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    q.append((i,j))
        
        while q:
            cur = q.popleft()
            r_cur,c_cur = cur[0], cur[1]

            for dx, dy in directions:
                r = r_cur + dx
                c = c_cur + dy

                if r > -1 and c > -1 and r < len(grid) and c < len(grid[0]) and grid[r][c] == 1:
                    #print(r,c)
                    grid[r][c] = grid[r_cur][c_cur]+1
                    q.append((r, c))
        
        res = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    return -1
                if (grid[i][j] > res):
                    res = grid[i][j]
        
        return max(res-2, 0)

        
