class Solution:
    def validPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s)-1
        count = 0
        while l <= r:
            #print("loop1:",l,r, count)
            if s[l] != s[r]:
               l +=1
               count +=1
            else:
                l +=1
                r -=1
        l = 0
        r = len(s)-1
        count1 = 0
        while l <= r:
            #print("loop2",l,r, count1)
            if s[l] != s[r]:
                r -=1
                count1 +=1
            else:
                l +=1
                r -=1
        
        if count > 1 and count1 > 1:
            return False
        else:
            return True
        