class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        res = 0
        def dfs(i,j,area):
            if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[i]) or grid[i][j] == 0:
                return 0
            
            grid[i][j] = 0

            return(       
            1 + 
            dfs(i+1,j,area) +
            dfs(i,j+1,area) +
            dfs(i-1,j,area) +
            dfs(i,j-1,area))

            


        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 1:
                    cur = dfs(i,j,0)
                    if cur > res:
                        res = cur
        
        return res

        