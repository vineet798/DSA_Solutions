class Solution:
    def matrixReshape(self, mat: List[List[int]], r: int, c: int) -> List[List[int]]:

        m = [[0] * c for i in range(r)]

        i1, j1 = 0,0

        if r * c != len(mat)*len(mat[0]):
            return mat
        
        for i in range(len(mat)):
            for j in range(len(mat[0])):
                m[i1][j1] = mat[i][j]
                j1 +=1
                if j1 >= c:
                    i1 +=1
                    j1 = 0
        
        return m
        