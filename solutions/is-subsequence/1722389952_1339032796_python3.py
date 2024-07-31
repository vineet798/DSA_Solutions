class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if len(s) == 1:
            if t.find(s) == -1:
                return False
        if len(s) != 0:
            location = t.find(s[0])
        for i in range(len(s)-1):
            if t.find(s[i+1],location+1) !=-1:
                location = t.find(s[i+1],location+1)
                continue
            else:
                return False
        return True
            
            
           