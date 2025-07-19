class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        queue = deque()
        directions = [(1,0),(0,1),(-1,0),(0,-1)]
        #visited = set()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    queue.append((i,j))
        
        while queue:

            r,c = queue.popleft()
            #visited.add((r,c))

            for dx, dy in directions:
                nr = r + dx
                nc = c + dy

                if nr > -1 and nc > -1 and nr < len(grid) and nc < len(grid[0]) and grid[nr][nc] == 1:
                    queue.append((nr,nc))
                    grid[nr][nc] = grid[r][c] + 1 

        res = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    return -1
                res = max(res, grid[i][j]-2)
        
        return res


                
            
                




        # for every clean orange, find it's minimum distance to the nearest bad orange
            
        