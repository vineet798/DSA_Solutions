class Solution:
    def largestGoodInteger(self, num: str) -> str:
        maxe = ""

        for i in range(len(num)-2):
            if num[i] == num[i+1] == num[i+2]:
                maxe  = max(maxe, num[i:i+3])
        
        return maxe
                
            
        