class Solution:
    def minOperations(self, s: str) -> int:
        count = 0
        count1 = 0
        for i in range(0,len(s)):
            if i%2 == 0 and s[i] == '0': 
                continue
            if i%2 == 1 and s[i] == '1':
                continue
            else:
                count += 1
        for i in range(0,len(s)):
            if i%2 == 0 and s[i] == '1': 
                continue
            if i%2 == 1 and s[i] == '0':
                continue
            else:
                count1 += 1
           
      
        return min(count1, count)
            


