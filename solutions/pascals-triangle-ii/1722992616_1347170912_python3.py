class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        pascal = [[1]]
        curr = []
      
        for i in range(1,rowIndex+1):
            curr = []
            for j in range(i+1):
                if j == 0:
                    curr.append(1)
                if j == len(pascal[i-1]):
                    curr.append(1)
                else:
                    if j+1 < len(pascal[i-1]):
                        curr.append(pascal[i-1][j]+pascal[i-1][j+1])
            pascal.append(curr)
        return pascal[rowIndex]
        