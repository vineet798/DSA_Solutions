class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0 
        r = len(matrix)*len(matrix[0])-1
        while l <= r:
            m = (l + r) // 2
            #print(m,l,r)
            #print(m//len(matrix[0]),m%len(matrix[0]))
            #print(matrix[m//len(matrix[0])][m%len(matrix[0])])
    
            if matrix[m//len(matrix[0])][m%len(matrix[0])] < target:
                m = (l + r) // 2
                l = m + 1
                #print(l)
            elif matrix[m//len(matrix[0])][m%len(matrix[0])] > target:
                m = (l + r) // 2
                #print(m)
                r = m - 1
                #print(r)
            else:
                return True
        
        return False
        #print(matrix[m//len(matrix)+1][m%len(matrix)])


        