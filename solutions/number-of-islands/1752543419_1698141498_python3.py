class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        count = 0
        visited = set()
        def dfs(i,j):
            #print(i,j)
            if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[i]):
                return
            if grid[i][j] == '0' or (i,j) in visited:
                return
            
            visited.add((i,j))

            dfs(i+1,j)
            dfs(i,j+1)
            dfs(i-1,j)
            dfs(i,j-1)



        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if (i,j) not in visited and grid[i][j] == '1':
                    #print(i,j)
                    dfs(i,j)
                    count = count + 1
                else:
                    continue
        
        return count