class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        for i in range(1,len(s)):
            if t.find(t[i-1],i) == s.find(s[i-1],i):
                continue
            else:
                return False
        
        return True


        