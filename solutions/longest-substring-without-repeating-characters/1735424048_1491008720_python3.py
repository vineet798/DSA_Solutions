class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        without_repeat = dict()
        longest = 0
        res = 0
        i = 0
        l = 0
        while i < len(s):
            if s[i] in without_repeat and without_repeat[s[i]] >= l:
                l = without_repeat[s[i]]+1
            
            without_repeat[s[i]] = i    
            i = i + 1

            #print(without_repeat)
            res = max(res, i-l)
        
        return res
            


            
            


        