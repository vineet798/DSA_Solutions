class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        
        combos = {'2' : ['a', 'b', 'c'],
                  '3' : ['d', 'e', 'f'],
                  '4' : ['g', 'h', 'i'],
                  '5' : ['j', 'k', 'l'],
                  '6' : ['m', 'n', 'o'],
                  '7' : ['p', 'q', 'r', 's'],
                  '8' : ['t', 'u', 'v'],
                  '9' : ['w', 'x', 'y', 'z']}
        
        res = []
        def dfs(i, cur):
            if i > len(digits)-1:
                res.append(cur)
                return
            
            for letter in combos[digits[i]]:
                dfs(i+1, cur + letter)
        
        dfs(0, "")
        return res