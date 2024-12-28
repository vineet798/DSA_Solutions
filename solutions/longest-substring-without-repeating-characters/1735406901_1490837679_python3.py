class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        without_repeat = dict()
        longest = 0
        res = 0
        i = 0
        while i < len(s):
            if s[i] in without_repeat:
                longest = 0
                i = without_repeat[s[i]]+1
                without_repeat = dict()
            else:
                without_repeat[s[i]] = i
                longest += 1
                i = i + 1

            #print(i)
            res = max(res, longest)
        
        return res
            


            
            


        