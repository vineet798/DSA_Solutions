class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        res = 0 
        letter_counter = {}
        maxfreq = 0
        for r in range(len(s)):
            if s[r] not in letter_counter:
                letter_counter[s[r]] = 1
            else:
                letter_counter[s[r]] +=1
            
            maxfreq = max(maxfreq, letter_counter[s[r]])

            
            #print(l, r, s[l],s[r], r+1-l,max(letter_counter.values()),letter_counter)
            if len(letter_counter) > 0:

                while (r+1-l) - maxfreq > k:
                    letter_counter[s[l]] -=1
                    l = l+1
                    
                
            res = max(res,r-l+1)        
        
        
        return res

            



        