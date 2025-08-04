class Solution:
    def isToeplitzMatrix(self, matrix: List[List[int]]) -> bool:
        
        for i in range(len(matrix[0])):
            r,c = 0,i
            while r < len(matrix) and c < len(matrix[0]):
                if matrix[r][c] == matrix[0][i]:
                    r +=1
                    c +=1
                else:
                    return False
        
        for i in range(len(matrix)):
            r,c = i,0
            while r < len(matrix) and c < len(matrix[0]):
                if matrix[r][c] == matrix[i][0]:
                    r +=1
                    c +=1
                else:
                    return False
        
        return True
        