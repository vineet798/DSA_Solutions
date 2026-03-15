class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        visited = set()
        def dfs(i,j):
            if i < 0 or j < 0:
                return 0
            if i >= len(grid) or j >= len(grid[0]):
                return 0
            if (i,j) in visited or grid[i][j] == 0:
                return 0
            
            visited.add((i,j))
            res = dfs(i+1, j) + dfs(i, j+1) + dfs(i-1, j) + dfs(i, j-1) + 1
            return res

        mx = 0
        size = 0
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if (i,j) not in visited and grid[i][j] == 1:
                    size = dfs(i,j)
                    if mx < size:
                        mx = size
        
        return mx
        

