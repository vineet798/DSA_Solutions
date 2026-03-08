class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        r = len(matrix)
        c = len(matrix[0])
        l, r = 0, (r*c)-1

        while l <= r:

            mid = (r + l) // 2
            row = mid // c if c != 0 else 0
            col = mid % c

            if target > matrix[row][col]:
                l = mid + 1
            elif target < matrix[row][col]:
                r = mid- 1
            else:
                return True
        
        return False
            
            




        