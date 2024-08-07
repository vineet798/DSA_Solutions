class Solution:
    def largestGoodInteger(self, num: str) -> str:
        max = -1
        s = ''
        for i in range(len(num)-2):
            if num[i] == num[i+1] == num[i+2]:
                if 3 * int(num[i]) > max:
                    max  = 3 * int(num[i])
                    s = '' + num[i] + num[i] + num[i]
        
        return s
                
            
        