class Solution:
    def largestLocal(self, grid: List[List[int]]) -> List[List[int]]:
        
        ml = [[0]*(len(grid)-2) for i in range(len(grid)-2)]

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if i-1 >= 0 and j-1 >= 0 and i+1 < len(grid) and j+1 < len(grid[0]):
                    m = -1
                    for a in range(-1,2):
                        for b in range(-1,2):
                            if grid[i+a][j+b] > m:
                                m = grid[i+a][j+b]
                    
                    ml[i-1][j-1] = m
        
        return ml

        