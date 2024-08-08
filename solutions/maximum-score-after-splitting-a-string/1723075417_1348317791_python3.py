class Solution:
    def maxScore(self, s: str) -> int:
        ocount = 0
        zcount = 0
        max = 0
        for i in range(len(s)):
            if s[i] == '1':
                ocount +=1
        
        for i in range(len(s)-1):
            if s[i] == '0':
                zcount +=1
            if s[i] == '1':
                ocount -=1
                print(ocount)
            if zcount + ocount > max:
                max = zcount + ocount
        return max
        