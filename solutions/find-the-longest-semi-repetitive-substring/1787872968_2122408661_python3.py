class Solution:
    def longestSemiRepetitiveSubstring(self, s: str) -> int:

        l = 0
        r = 0
        adj_count = 0
        res = 0

        while r < len(s):
            if adj_count <= 1:
                if r+1 < len(s) and s[r] == s[r+1]:
                    adj_count += 1
                r += 1
            else:
                if s[l] == s[l+1]:
                    adj_count -= 1
                l += 1
            
            res = max(res, r-l)
        
        return res
                
        