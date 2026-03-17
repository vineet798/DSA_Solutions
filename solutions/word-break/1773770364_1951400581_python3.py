class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        
        memo = {}
        def dfs(i):
            
            if i == len(s):
                return True
            if i in memo:
                return memo[i]
            
            res = False
            for word in wordDict:
                if s[i:i+len(word)] == word:
                    if dfs(i+len(word)):
                        memo[i] = True
                        res = True
                    else:
                        memo[i] = False
            
            return res
        
        return dfs(0)

            
            

