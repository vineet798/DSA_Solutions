class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
       #dont forget to handle if there are no two equal chars
        res = ""
        index = {}
        index1 = {}
        for i in range(len(s)):
            index[s[i]] = i
        for j in range(len(s)-1,-1,-1):
            index1[s[j]] = j
        
        for k in index:
            index[k] -= index1[k]
        
        return max(index.values())-1


            
        