class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        pascal = [1]
        curr = []
        prev = []
        curr = pascal
        for i in range(0,rowIndex):
            curr = [0] * (len(pascal) + 1)
            for j in range(len(pascal)):
                curr[j] += pascal[j]
                curr[j+1] += pascal[j]
            
            pascal = curr
        
        return pascal

                
            

        return prev
        